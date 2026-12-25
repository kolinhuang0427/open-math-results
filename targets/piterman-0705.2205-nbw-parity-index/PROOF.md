# Proof: The Exact Maximum Parity Index of $n$-State NBWs Is $2n - 1$ ($n \ge 2$)

We resolve the open question in Section 5 (*Conclusions and Future Work*, VoR p. 19; `lmcs.tex:1985–1992`) of Nir Piterman, *From Nondeterministic Büchi and Streett Automata to Deterministic Parity Automata*, *Logical Methods in Computer Science* `3(3:5):1–21` (2007), `doi:10.2168/LMCS-3(3:5)2007`:

> **Question.** For an $n$-state nondeterministic Büchi word automaton (NBW), Piterman's determinization outputs an equivalent complete deterministic parity word automaton (DPW) with $2n$ priorities. Are $2n$ priorities necessary (as opposed to $n$ priorities suggested by $L_n$)?

**Main Theorem.** *For every $n \ge 1$, let $M(n)$ be the least integer $c$ such that every $n$-state NBW $\mathcal{N}$ over a finite alphabet $\Sigma$ has an equivalent complete DPW with at most $c$ priorities (under the `min-even` acceptance condition: a run is accepting iff the least priority occurring infinitely often is even). Then:*
$$M(1) = 2, \qquad M(n) = 2n - 1 \quad \text{for all } n \ge 2.$$
*(The exact same values $M(1)=2$ and $M(n)=2n-1$ hold for both state-based and transition-based parity automata, and under all four parity conventions: `min-even`, `min-odd`, `max-even`, `max-odd`.)*

*(Non-claim: The analogous question for nondeterministic Streett automata — NSW, `lmcs.tex:1992` — is not addressed here.)*

---

## 1. Case $n = 1$: $M(1) = 2$

- **Lower bound ($M(1) \ge 2$):** Over $\Sigma = \{a, b\}$, the 1-state NBW with $Q = \{0\}$, $q_0 = 0$, $\alpha = \{0\}$, $\delta(0, a) = \{0\}$, and $\delta(0, b) = \emptyset$ recognizes $L = \{a\}^\omega$. Any 1-priority complete DPW accepts either $\Sigma^\omega$ or $\emptyset$, neither of which equals $\{a\}^\omega$. Thus $M(1) \ge 2$.
- **Upper bound ($M(1) \le 2$):** Given any 1-state NBW $\mathcal{N} = (\Sigma, \{0\}, \delta, 0, \alpha)$, if $\alpha = \emptyset$ then $L(\mathcal{N}) = \emptyset$ (1 priority). Otherwise $\alpha = \{0\}$, and $L(\mathcal{N}) = (\Sigma_0)^\omega$ where $\Sigma_0 = \{\sigma \in \Sigma : 0 \in \delta(0, \sigma)\}$. A 2-state complete DPW with initial state $q_{\mathrm{ok}}$ (priority $0$, self-looping on $\Sigma_0$ and transitioning to $q_{\mathrm{dead}}$ on $\Sigma \setminus \Sigma_0$) and sink $q_{\mathrm{dead}}$ (priority $1$, self-looping on $\Sigma$) recognizes $L(\mathcal{N})$ with $2$ priorities $\{0, 1\}$. (Equivalently, Piterman's construction for $n=1$ uses only $\{0, 1\}$.)

---

## 2. Lower Bound for All $n \ge 2$: $M(n) \ge 2n - 1$

### 2.1. The Witness Family $A_n$

Fix $n \ge 2$. Define the $n$-state, $(2n-1)$-letter, single-accepting-state NBW
$$A_n = (\Sigma_n, Q, \delta, 0, \{n-1\}),$$
where $Q = \{0, 1, \dots, n-1\}$, initial state $0$, accepting set $\alpha = \{n-1\}$, and alphabet
$$\Sigma_n = \{e_0, e_1, \dots, e_{n-1}, f_1, \dots, f_{n-1}\} \qquad (|\Sigma_n| = 2n - 1).$$
The transition function $\delta : Q \times \Sigma_n \to 2^Q$ is:
- For $e_0$: $\delta(0, e_0) = \{0\}$, and $\delta(i, e_0) = \emptyset$ for all $i \ge 1$.
- For $e_j$ ($1 \le j \le n-1$):
  $$\delta(i, e_j) = \begin{cases} \{i\} & \text{if } i < j - 1, \\ \{j - 1\} & \text{if } i = j, \\ \emptyset & \text{if } i = j - 1 \text{ or } i > j. \end{cases}$$
- For $f_j$ ($1 \le j \le n-1$):
  $$\delta(i, f_j) = \begin{cases} \{i\} & \text{if } i < j - 1, \\ \{j - 1, j\} & \text{if } i = j - 1, \\ \{j\} & \text{if } i = j, \\ \emptyset & \text{if } i > j. \end{cases}$$

### 2.2. Summary Words $S_t$ and Block Words $w_2, \dots, w_{2n}$

For any finite word $x \in \Sigma_n^+$, write $i \xrightarrow{x} j$ if there is a run of $A_n$ from $i$ to $j$ on $x$, and write $i \xrightarrow{x}{}^* j$ if there is such a run that visits the accepting state $n - 1$ at least once **at a strictly positive step** (i.e., after reading at least one letter of $x$).

Define words $S_{n-1}, S_{n-2}, \dots, S_1 \in \Sigma_n^+$ by backward recursion:
$$S_{n-1} \triangleq f_{n-1}, \qquad S_t \triangleq f_t f_{t+1} \cdots f_{n-1} \, e_{n-1} e_{n-2} \cdots e_{t+1} \, S_{t+1} \quad (1 \le t \le n - 2).$$

**Lemma 1 (Action of $S_t$).** *For every $t \in \{1, \dots, n-1\}$ and every $i \in Q$:*
1. *If $i < t - 1$: $i \xrightarrow{S_t} j$ iff $j = i$, and never $i \xrightarrow{S_t}{}^* j$.*
2. *If $i = t - 1$: $i \xrightarrow{S_t} j$ iff $j \in \{t - 1, t, \dots, n - 1\}$, and $i \xrightarrow{S_t}{}^* j$ iff $j \in \{t, \dots, n - 1\}$.*
3. *If $i = t$: $i \xrightarrow{S_t} j$ iff $j \in \{t, \dots, n - 1\}$, and $i \xrightarrow{S_t}{}^* j$ iff $j \in \{t, \dots, n - 1\}$.*
4. *If $i > t$: no $j$ satisfies $i \xrightarrow{S_t} j$.*

*Proof.* Backward induction on $t$.
- **Base case ($t = n - 1$):** $S_{n-1} = f_{n-1}$. By definition, $i < n-2 \implies i \mapsto \{i\}$ (without hitting $n-1$); $n-2 \mapsto \{n-2, n-1\}$ (hitting $n-1$ strictly at the end iff landing in $n-1$); $n-1 \mapsto \{n-1\}$ (hitting $n-1$); no $i > n-1$ exists. Exact match!
- **Inductive step ($1 \le t \le n - 2$):** Write $S_t = P_t \cdot E_t \cdot S_{t+1}$ where $P_t = f_t \cdots f_{n-1}$ and $E_t = e_{n-1} \cdots e_{t+1}$.
  - On $P_t = f_t \cdots f_{n-1}$: every $f_r$ ($r \ge t$) fixes all $i < t - 1$; sends $t - 1$ to $\{t - 1, t, \dots, r\}$ (by induction on $r$: $f_t$ sends $t-1 \mapsto \{t-1, t\}$ and $t \mapsto \{t\}$, and each $f_{r+1}$ fixes $t-1, \dots, r-1$, splits $r \mapsto \{r, r+1\}$, and kills $> r$); sends $t$ to $\{t, \dots, r\}$; and kills all $i > t$ (already $f_t$ kills all $i > t$). After $f_{n-1}$, the only state in $\alpha$ is $n - 1$, reached only at the final step of $P_t$ (since no $f_r$ with $r < n - 1$ can reach $n - 1$!).
    Thus $P_t$ sends:
    - $i < t - 1 \mapsto \{i\}$ (no visit to $n-1$),
    - $t - 1 \mapsto \{t - 1, t, \dots, n - 1\}$ (visiting $n-1$ iff landing at $n-1$),
    - $t \mapsto \{t, \dots, n - 1\}$ (visiting $n-1$ iff landing at $n-1$),
    - $i > t \mapsto \emptyset$.
  - On $E_t = e_{n-1} \cdots e_{t+1}$: each $e_r$ ($r$ descending from $n - 1$ down to $t + 1$) fixes all $i < r - 1$, kills $r - 1$ and all $i > r$, and maps $r \mapsto r - 1$! By descending induction on $r$:
    - every $i \le t - 1$ satisfies $i < r - 1$ for all $r \ge t + 1$, so $i \mapsto \{i\}$ (never visiting $n - 1$, since $i \le t - 1 < n - 1$);
    - every $i \in \{t, \dots, n - 2\}$ is killed by $e_{i+1}$ (since $i = (i + 1) - 1$, and $e_{n-1}, \dots, e_{i+2}$ fixed $i$);
    - $i = n - 1$ maps deterministically along $n - 1 \xrightarrow{e_{n-1}} n - 2 \xrightarrow{e_{n-2}} \cdots \xrightarrow{e_{t+1}} t$ (never visiting $n - 1$ at a strictly positive step, though it left $n - 1$ at the end of $P_t$!).
  - Combining $P_t \cdot E_t$:
    - $i < t - 1 \mapsto \{i\}$ (no $\alpha$),
    - $t - 1 \mapsto \{t - 1\}$ (no $\alpha$) $\cup \{t\}$ (**with $\alpha$**, via $t - 1 \xrightarrow{P_t} n - 1 \xrightarrow{E_t} t$!),
    - $t \mapsto \{t\}$ (**with $\alpha$**, via $t \xrightarrow{P_t} n - 1 \xrightarrow{E_t} t$!),
    - $i > t \mapsto \emptyset$.
  - Now compose with $S_{t+1}$ using the induction hypothesis for $t + 1$:
    - $i < t - 1$: $i \xrightarrow{P_t E_t} i < t \implies i \xrightarrow{S_{t+1}} i$ (no $\alpha$).
    - $i = t - 1$: from $t - 1 < t$, $S_{t+1}$ gives $t - 1$ (no $\alpha$); from $t$ (already carrying $\alpha$!), $S_{t+1}$ gives $\{t, \dots, n - 1\}$ (all carrying $\alpha$!).
    - $i = t$: from $t$ (already carrying $\alpha$!), $S_{t+1}$ gives $\{t, \dots, n - 1\}$ (all carrying $\alpha$!).
    - $i > t$: dead after $P_t E_t$. $\square$

Now define the $2n - 1$ block words $w_2, w_3, \dots, w_{2n} \in \Sigma_n^+$:
$$\begin{aligned}
w_{2n}   &\triangleq S_{n-1} = f_{n-1}, \\
w_{2t}   &\triangleq e_t \cdot S_t && (1 \le t \le n - 1), \\
w_3      &\triangleq e_0 \cdot S_1, \\
w_{2t+1} &\triangleq f_{t-1} \cdot S_t && (2 \le t \le n - 1).
\end{aligned}$$

Notice that every letter $e_j$ ($0 \le j \le n-1$) and $f_j$ ($1 \le j \le n-1$) sends every state in $\{0, \dots, n-2\}$ to a subset of $\{0, \dots, n-1\}$; in fact, **only $n - 1 \in \alpha$**, and before entering $S_t$, neither $e_t$ (for $t \le n-1$), nor $e_0$, nor $f_{t-1}$ (for $t \le n-1$) can land in $n - 1$ (since $e_t$ lands in $\{0, \dots, t-1\}$ and $t - 1 \le n - 2$; $e_0$ lands in $\{0\}$; $f_{t-1}$ lands in $\{0, \dots, t-1\}$ and $t - 1 \le n - 2$). Therefore, **a run on any $w_k$ visits $\alpha = \{n-1\}$ at a strictly positive step iff its $S$-suffix does!** Reading off directly from Lemma 1 gives the exact action table of $w_2, \dots, w_{2n}$ (asterisk $*$ marks paths visiting $\alpha$ at a strictly positive step):
- **$w_{2n}$:** $i \mapsto \{i\}$ ($i < n-2$), $n-2 \mapsto \{n-2, (n-1)^*\}$, $n-1 \mapsto \{(n-1)^*\}$.
- **$w_{2t}$ ($1 \le t \le n-1$):** $i \mapsto \{i\}$ ($i < t-1$), $t \mapsto \{t-1, t^*, (t+1)^*, \dots, (n-1)^*\}$, all other $i \mapsto \emptyset$.
- **$w_3$:** $0 \mapsto \{0, 1^*, 2^*, \dots, (n-1)^*\}$, all $i \ge 1 \mapsto \emptyset$.
- **$w_{2t+1}$ ($2 \le t \le n-1$):** $i \mapsto \{i\}$ ($i < t-2$), $t-2 \mapsto \{t-2, t-1, t^*, \dots, (n-1)^*\}$, $t-1 \mapsto \{t-1, t^*, \dots, (n-1)^*\}$, all $i \ge t \mapsto \emptyset$. *(Indeed, $t-2 \xrightarrow{f_{t-1}} \{t-2, t-1\}$, and composing with $S_t$ yields $\{t-2\}$ without $*$ from $t-2$, and $\{t-1\}$ without $*$ plus $\{t^*, \dots, (n-1)^*\}$ with $*$ from $t-1$.)*

*(Check surjectivity onto $Q$! Define for a set $T \subseteq Q$ and word $x$: $\delta(T, x) \triangleq \bigcup_{i \in T} \delta(i, x)$. Directly from the table above: $\delta(\{0\}, S_1) = Q$, and $\delta(Q, w_k) = Q$ for every $k \in \{2, \dots, 2n\}$!)*

### 2.3. Exact Reduction from $L_{2n-1}$ to $L(A_n)$

Let $L_{2n-1} \triangleq \{u \in \{2, \dots, 2n\}^\omega \mid \min(\inf(u)) \text{ is even}\}$, and define $h : \{2, \dots, 2n\}^\omega \to \Sigma_n^\omega$ by $h(k_0 k_1 k_2 \cdots) \triangleq w_{k_0} w_{k_1} w_{k_2} \cdots$.

**Lemma 2 (Reduction).** *For every $u = k_0 k_1 \cdots \in \{2, \dots, 2n\}^\omega$:*
$$S_1 \cdot h(u) \in L(A_n) \;\Longleftrightarrow\; u \in L_{2n-1}.$$

*Proof.* Let $m \triangleq \min(\inf(u)) \in \{2, \dots, 2n\}$, and pick $r_0 \in \mathbb{N}$ such that $k_r \ge m$ for all $r \ge r_0$.

- **Case 1: $m = 2t + 1$ is odd ($1 \le t \le n - 1$).** We show $S_1 \cdot h(u) \notin L(A_n)$.
  Partition $Q = L \sqcup H$ where $L = \{0, \dots, t - 1\}$ and $H = \{t, \dots, n - 1\}$. Inspect the table above for every $k \ge 2t + 1$:
  - If $k = 2s$ ($t + 1 \le s \le n - 1$): every $i \in L$ satisfies $i \le t - 1 < s - 1$, so $i \mapsto \{i\}$ (no $*$); and for every $i \in H$, either $i < s - 1$ (so $i \mapsto \{i\} \subseteq H$), $i = s$ (so $i \mapsto \{s - 1, \dots, n - 1\} \subseteq H$, since $s - 1 \ge t$), or $i$ dies ($i = s - 1$ or $i > s$).
  - If $k = 2s + 1$ ($t + 1 \le s \le n - 1$): every $i \in L$ satisfies $i \le t - 1 \le s - 2$, so either $i \mapsto \{i\}$ (no $*$) or ($i = t - 1 = s - 2$) $i \mapsto \{t - 1, t, \dots, n - 1\}$ with no $*$ on $t - 1$; and for every $i \in H$, either $i < s - 2$ (so $i \mapsto \{i\} \subseteq H$), $i \in \{s - 2, s - 1\}$ (so $i \mapsto \{i, \dots, n - 1\} \subseteq H$, since $i \ge t$), or $i$ dies ($i \ge s$).
  - If $k = 2n$: every $i \in L$ satisfies $i \le t - 1 \le n - 2$, so either $i \mapsto \{i\}$ (no $*$) or ($i = t - 1 = n - 2$) $i \mapsto \{n - 2, (n - 1)^*\}$ with no $*$ on $n - 2$; and for every $i \in H$, either $i < n - 2$ (so $i \mapsto \{i\} \subseteq H$), $i = n - 2$ (so $i \mapsto \{n - 2, (n - 1)^*\} \subseteq H$), or $i = n - 1$ (so $i \mapsto \{(n - 1)^*\} \subseteq H$).
  - If $k = 2t + 1$ ($= m$): every path from $L$ to $L$ has no $*$; and **every state in $H$ maps to $\emptyset$!**

  Hence, for every $k \ge 2t + 1$: (a) no path in $w_k$ goes from $H$ to $L$; (b) no path in $w_k$ from $L$ to $L$ visits $\alpha$; and (c) $w_{2t+1}$ kills all of $H$.
  Now consider any infinite run $\rho$ of $A_n$ on $S_1 \cdot h(u)$, and let $q_r \in Q$ be its state immediately before block $w_{k_r}$. By (a), if $q_{r_1} \in H$ for some $r_1 \ge r_0$, then $q_r \in H$ for all $r \ge r_1$; picking $r_2 \ge r_1$ with $k_{r_2} = 2t + 1$ contradicts (c). Thus $q_r \in L$ for all $r \ge r_0$. By (b), $\rho$ never visits $\alpha$ at any strictly positive step inside any block $w_{k_r}$ ($r \ge r_0$). Since $q_{r_0} \in L$ and $n - 1 \in H$ (so $q_{r_0} \neq n - 1$), $\rho$ never visits $\alpha$ after block $r_0$, and is therefore rejecting. Hence $S_1 \cdot h(u) \notin L(A_n)$.

- **Case 2: $m = 2t$ is even ($1 \le t \le n$).** We show $S_1 \cdot h(u) \in L(A_n)$.
  - *Subcase $t = n$ ($m = 2n$):* Then $k_r = 2n$ (i.e., $w_{k_r} = f_{n-1}$) for all $r \ge r_0$. Since $\delta(\{0\}, S_1 w_{k_0} \cdots w_{k_{r_0-1}}) = Q \ni n - 1$, reach state $n - 1$ before block $r_0$ and take $n - 1 \xrightarrow{f_{n-1}} n - 1$ forever. Accepting!
  - *Subcase $1 \le t \le n - 1$:* Let $r_1 < r_2 < r_3 < \cdots$ be all indices $r \ge r_0$ such that $k_r = 2t$. Define $H_t \triangleq \{t, \dots, n - 1\}$. Verify two one-line closure facts from the action table:
    - **(i)** For every $k \ge 2t + 2$: $\delta(H_t, w_k) = H_t$ and $t - 1 \in \delta(t - 1, w_k)$.
      *(Check: for $k = 2s$ with $s \ge t + 1$, $t - 1 < s - 1 \implies t - 1 \mapsto \{t - 1\}$, while $\{i \in H_t : i < s - 1\} \cup \{s - 1, \dots, n - 1\} = H_t$ is the image of $H_t$ since $s \in H_t$! For $k = 2s + 1$ with $s \ge t + 1$, $t - 1 \le s - 2 \implies t - 1 \in \delta(t - 1, w_k)$, while $s - 1 \ge t \implies s - 1 \in H_t$ maps to $\{s - 1, \dots, n - 1\}$ and $\{t, \dots, s - 2\}$ map into themselves, giving $\delta(H_t, w_k) = H_t$! For $k = 2n$, $t - 1 \le n - 2 \implies t - 1 \in \delta(t - 1, w_{2n})$, and $\delta(H_t, w_{2n}) = H_t$ since $n - 1 \in H_t$ and either $t = n - 1$ or $n - 2 \in H_t$!)*
    - **(ii)** For $k = 2t + 1$: $t - 1 \in \delta(t - 1, w_{2t+1})$, and $t - 1 \xrightarrow{w_{2t+1}}{}^* j$ for every $j \in H_t$. *(Immediate from the table for $w_3$ when $t = 1$ and $w_{2t+1}$ when $t \ge 2$!)*

    Consequently, for **every** finite word $v = w_{j_1} \cdots w_{j_p}$ with all $j_\ell \ge 2t + 1$, there exists a run of $A_n$ from $t$ to $t$ on $w_{2t} \cdot v$ that visits $\alpha = \{n - 1\}$ at least once:
    - If no $j_\ell$ equals $2t + 1$ (including $p = 0$): by (i), $\delta(H_t, v) = H_t \ni t$, so pick $h \in H_t$ with $h \xrightarrow{v} t$; since $t \xrightarrow{w_{2t}}{}^* h$, concatenating gives $t \xrightarrow{w_{2t} v}{}^* t$!
    - Otherwise, let $\ell^*$ be the **last** index with $j_{\ell^*} = 2t + 1$, writing $v = v_1 \cdot w_{2t+1} \cdot v_2$ where $v_1 \in \{w_k : k \ge 2t+1\}^*$ and $v_2 \in \{w_k : k \ge 2t+2\}^*$. By (i), $\delta(H_t, v_2) = H_t \ni t$, so pick $h \in H_t$ with $h \xrightarrow{v_2} t$. By (ii), $t - 1 \xrightarrow{w_{2t+1}}{}^* h$. By (i) and (ii), $t - 1 \xrightarrow{v_1} t - 1$. And $t \xrightarrow{w_{2t}} t - 1$. Concatenating gives $t \xrightarrow{w_{2t} v_1 w_{2t+1} v_2}{}^* t$!

    Finally, since $\delta(\{0\}, S_1 w_{k_0} \cdots w_{k_{r_1 - 1}}) = Q \ni t$, choose a finite run from $0$ to $t$ on $S_1 w_{k_0} \cdots w_{k_{r_1 - 1}}$, and concatenate the accepting segments $t \xrightarrow{w_{k_{r_i}} \cdots w_{k_{r_{i+1}-1}}}{}^* t$ for all $i = 1, 2, \dots$. This yields an accepting run of $A_n$ on $S_1 \cdot h(u)$. $\square$

### 2.4. Self-Contained Lower Bound: $L_d$ Requires $d$ Priorities

**Lemma 3 (Parity Chain Lower Bound).** *Let $\mathcal{D} = (\Gamma, S, s_0, \delta, p)$ be a complete deterministic transition-parity automaton (with $p : S \times \Gamma \to \mathbb{Z}$, accepting iff $\min(\inf(p))$ is even). Suppose $\Gamma = \{c_1, \dots, c_d\}$ ($d \ge 1$) and $b \in \{0, 1\}$ are such that for every $u \in \Gamma^\omega$, $\mathcal{D}$ accepts $u$ iff $\min\{i \in \{1, \dots, d\} : c_i \in \inf(u)\} \equiv b + 1 \pmod 2$. Then the range of $p$ contains a strictly increasing chain of $d$ priorities $p_1 < p_2 < \cdots < p_d$ with $p_i \equiv b + i - 1 \pmod 2$; in particular, $|\operatorname{im}(p)| \ge d$.*

*Proof.* Induction on $d \ge 1$ (strengthening the statement to start at any state $q \in S$, restricting to transitions reachable from $q$ under $\Gamma^*$).
- **Base case ($d = 1$):** From $q$, reading $c_1^\omega$ enters a cycle whose minimum priority $p_1$ has parity $b$.
- **Inductive step ($d \ge 2$):** Let $S_q = \{\hat\delta(q, x) : x \in \Gamma^*\}$ (finite and nonempty). Choose a bottom strongly connected component (BSCC) $C \subseteq S_q$ of the directed graph induced by $\Gamma$-transitions (so $C$ is finite, nonempty, strongly connected under $\Gamma$, and $\delta(x, c) \in C$ for all $x \in C, c \in \Gamma$). Let $p_1 \triangleq \min\{p(x, c) : x \in C, c \in \Gamma\}$.
  - *If $p_1 \equiv 1 - b \pmod 2$:* Pick $(x, c_j) \in C \times \Gamma$ with $p(x, c_j) = p_1$, set $y = \delta(x, c_j) \in C$ and $z = \delta(y, c_1) \in C$, and by strong connectivity of $C$ pick a $\Gamma$-path $\pi : z \to^* x$ in $C$. Fix a $\Gamma$-path $\alpha : q \to^* x$. The infinite word $u = \alpha \cdot (c_j c_1 \pi)^\omega$ contains $c_1$ infinitely often (so must be accepted iff $b = 0$), yet the run of $\mathcal{D}$ on $u$ eventually stays in $C$ and visits $(x, c_j)$ infinitely often, so its minimum recurring priority is $p_1 \equiv 1 - b \pmod 2$. Contradiction!
  - *Thus $p_1 \equiv b \pmod 2$.* Let $\Gamma' \triangleq \{c_2, \dots, c_d\}$, and choose a BSCC $C' \subseteq C$ under $\Gamma'$. We claim every transition $(x, c_j) \in C' \times \Gamma'$ satisfies $p(x, c_j) > p_1$. Indeed, since $C' \subseteq C$, $p(x, c_j) \ge p_1$; if $p(x, c_j) = p_1$, set $y = \delta(x, c_j) \in C'$ and $z = \delta(y, c_2) \in C'$, pick a $\Gamma'$-path $\pi : z \to^* x$ in $C'$, and pick a $\Gamma$-path $\alpha : q \to^* x$. Then $\alpha \cdot (c_j c_2 \pi)^\omega$ has infinite tail in $(\Gamma')^\omega$ containing $c_2$ infinitely often (so its minimum recurring index is $2$, and $2 \equiv b + 1 \pmod 2$ iff $b = 1$, so it must be accepted iff $b = 1$), whereas its minimum recurring priority is $p_1 \equiv b \pmod 2$. Contradiction!
    Now pick any $q' \in C'$ and a $\Gamma$-path $\alpha' : q \to^* q'$. For every $u \in (\Gamma')^\omega$, $\mathcal{D}$ accepts $u$ from $q'$ iff it accepts $\alpha' u$ from $q$ iff $\min\{i \in \{2, \dots, d\} : c_i \in \inf(u)\} \equiv b + 1 \pmod 2$ iff $\min\{r \in \{1, \dots, d - 1\} : c_{r+1} \in \inf(u)\} \equiv (1 - b) + 1 \pmod 2$. Applying the induction hypothesis to $(q', \Gamma', 1 - b)$ on the closed component $C'$ (all of whose $\Gamma'$-transitions have priority $> p_1$) yields $p_2 < \cdots < p_d$ with $p_2 > p_1$ and $p_i \equiv (1 - b) + (i - 2) \equiv b + i - 1 \pmod 2$. Prepending $p_1$ completes the induction! $\square$

**Corollary ($M(n) \ge 2n - 1$ for all $n \ge 2$).** Suppose $\mathcal{D} = (\Sigma_n, S, s_0, \delta, p)$ is any complete DPW (state- or transition-based) recognizing $L(A_n)$. (If state-based, push each state's priority to its outgoing transitions: $p_T(s, \sigma) \triangleq p(s)$.) Define a complete transition-parity DPW $\mathcal{D}'$ over $\Gamma = \{2, 3, \dots, 2n\}$ (size $d = 2n - 1$) with state set $S$, initial state $s_0' \triangleq \hat\delta(s_0, S_1)$, transition $\delta'(s, k) \triangleq \hat\delta(s, w_k)$, and priority $p'(s, k) \triangleq$ the minimum of $p_T$ along the path from $s$ reading $w_k$. Then $\operatorname{im}(p') \subseteq \operatorname{im}(p_T) \subseteq \operatorname{im}(p)$, and for every $u \in \Gamma^\omega$, $\mathcal{D}'$ accepts $u$ iff $\mathcal{D}$ accepts $S_1 \cdot h(u)$ iff $u \in L_{2n-1}$ (by Lemma 2). By Lemma 3 (with $d = 2n - 1$, $b = 0$, $c_i = i + 1$), $|\operatorname{im}(p)| \ge |\operatorname{im}(p')| \ge 2n - 1$.

*(All 4 parity conventions: for `min-odd`, add $1$ to $p$; for `max-even`, negate $p$; for `max-odd`, take $1 - p$. In every case the exact priority count $|\operatorname{im}(p)|$ is unchanged!)*

---

## 3. Upper Bound for All $n \ge 2$: $M(n) \le 2n - 1$

Let $\mathcal{N} = (\Sigma, Q, \delta, s_0, \alpha)$ be any $n$-state NBW with $n \ge 2$. If $\alpha = \emptyset$, then $L(\mathcal{N}) = \emptyset$ is recognized by a 1-state, 1-priority DPW. Assume $\alpha \neq \emptyset$.

Consider Piterman's compact Safra-tree DPW $\mathcal{D} = (\Sigma, D, \rho, d_0, \langle F_0, \dots, F_{2n-1}\rangle)$ from `lmcs.tex:828–915` (with priorities $p(d) = i$ for $d \in F_i$, and $p(d) = 1$ for the rejecting sink $e = 1$), which satisfies $L(\mathcal{D}) = L(\mathcal{N})$ (Piterman Theorem 3.7, p. 9 / `thm:language equivalence DPW`). Recall the six steps defining $d' = \rho(d, \sigma)$ (`lmcs.tex:868–915`):
1. Replace every node label $l(v)$ by $\delta(l(v), \sigma)$.
2. For each node $v$ with $l(v) \cap \alpha \neq \emptyset$, add a new child $v'$ labeled $l(v) \cap \alpha$ with the least unused name $> \max$ used name.
3. For each sibling $v'$ with $M(v') < M(v)$, remove $l(v')$ from $v$ and its descendants.
4. For each *green* node $v$ (whose label equals the union of its children's labels, with nonempty label and children), remove all strict descendants of $v$. Let $f \triangleq \min(\{n + 1\} \cup \{M(v) : v \text{ green}\})$.
5. Remove all empty nodes. Let $e \triangleq \min(\{n + 1\} \cup \{M(v) : v \text{ removed in steps 1–5}\})$.
6. Compact surviving node names consecutively into $\{1, \dots, |N_{d'}|\}$.

The priority of $d'$ is:
- $1$ if $e = 1$ (rejecting sink, empty root);
- $0$ ($F_0$) if $f = 1$ and $e > 1$;
- $2i + 1$ ($F_{2i+1}$) if $e = i + 2$ and $f \ge e$ ($0 \le i \le n - 2$);
- $2i + 2$ ($F_{2i+2}$) if $f = i + 2$ and $e > f$ ($0 \le i \le n - 2$);
- $2n - 1$ ($F_{2n-1}$) if $e = f = n + 1$.

**Claim.** *Whenever $d$ is non-sink and $d' = \rho(d, \sigma)$ has $e = f = n + 1$ (assuming $\alpha \neq \emptyset$), we have $|N_d| \le n - 1$.*

*Proof.* Suppose for contradiction $|N_d| = n$. In any valid Safra tree, the sets $\tilde{l}(v) \triangleq l(v) \setminus \bigcup_{c \text{ child of } v} l(c)$ are pairwise disjoint nonempty subsets of $Q$, so $|N_{d'}| \le |Q| = n$. Let $l_1(v)$ and $l_3(v)$ denote the label of node $v$ immediately after steps 1 and 3, respectively. Note that every node $v \in N_d$ survives steps 1–5 (since $e = n + 1$) and no node $v \in N_d$ is green in step 4 (since $f = n + 1$). In particular, after step 3, the original nodes $N_d$ satisfy: sibling labels are pairwise disjoint, and for every $v \in N_d$, $l_3(v) \setminus \bigcup_{c \in N_d \text{ child of } v} l_3(c)$ is nonempty (if it were empty for some $v \in N_d$, since $e = n + 1$ ensures $l_3(v) \neq \emptyset$, $v$ would have nonempty label and at least one child in $N_d$, and $l_3(v)$ would equal the union of the labels of $v$'s children — even including any new child created in step 2, since steps 2–3 preserve $l_3(v') \subseteq l_3(v)$ — making $v$ green in step 4, contradicting $f = n + 1$!). Thus these $n$ sets are pairwise disjoint nonempty subsets of $l_3(\mathrm{root}) \subseteq l_1(\mathrm{root}) \subseteq Q$, forcing $|l_3(\mathrm{root})| = n$ and hence **$l_3(\mathrm{root}) = Q$**.

Since $\alpha \neq \emptyset$, pick $s \in \alpha \subseteq l_3(\mathrm{root})$. Take a deepest node $v \in N_d$ with $s \in l_3(v)$ (so $s \notin l_3(c)$ for every existing child $c \in N_d$ of $v$). Then:
- $s \in l_1(v)$ (since $l_3(v) \subseteq l_1(v)$), and $s$ does not belong to $l_1(c)$ for any existing child $c \in N_d$ of $v$ (if some such child contained $s$ after step 1, let $c_0$ be the one with smallest name $M(c_0)$; step 3 could not remove $s$ from $c_0$ via any older sibling of $c_0$ by minimality, nor via any older sibling of $v$ or an ancestor of $v$ since $s \in l_3(v)$, so $s \in l_3(c_0)$, contradicting the choice of $v$).
- In step 2, since $s \in l_1(v) \cap \alpha$, $v$ receives a new youngest child $v'$ labeled $l_1(v) \cap \alpha \ni s$ with name $M(v') > n$ (hence greater than all existing children of $v$).
- In step 3, $s$ is not removed from $v'$ (neither by any existing child of $v$, checked above, nor by any older sibling of $v$ or an ancestor of $v$, since $s \in l_3(v)$).
- In step 4, neither $v$ nor any ancestor of $v$ is green (since $f = n + 1$), so $v'$ is not deleted.
- In step 5, $s \in l_3(v')$, so $v'$ is nonempty and survives.

Therefore $N_d \cup \{v'\}$ all survive into $d'$, giving $|N_{d'}| \ge n + 1 > n$, a contradiction. $\square$

**Definition of the $(2n - 1)$-priority DPW $\widetilde{\mathcal{D}}$:**
Define a transition-parity DPW $\widetilde{\mathcal{D}}$ with the **exact same state set $D$, initial state $d_0$, and transition function $\rho$** as $\mathcal{D}$, and transition priority $\tilde{p}(d, \sigma) \in \{0, 1, \dots, 2n - 2\}$ given by:
$$\tilde{p}(d, \sigma) \triangleq \begin{cases} 2|N_d| - 1 & \text{if } d \text{ is non-sink and } \rho(d, \sigma) \in F_{2n-1} \text{ (i.e., } e = f = n + 1\text{)}, \\ p(\rho(d, \sigma)) & \text{otherwise.} \end{cases}$$
*(By the Claim above, whenever $d$ is non-sink and $e = f = n + 1$, we have $1 \le |N_d| \le n - 1$, so $2|N_d| - 1 \in \{1, 3, \dots, 2n - 3\} \subseteq \{0, 1, \dots, 2n - 2\}$! All other transitions have $p(d') \in \{0, 1, \dots, 2n - 2\}$. Hence $\widetilde{\mathcal{D}}$ uses **at most $2n - 1$ priorities**!)*

**Proof that $L(\widetilde{\mathcal{D}}) = L(\mathcal{D}) = L(\mathcal{N})$:**
Let $w = \sigma_0 \sigma_1 \cdots \in \Sigma^\omega$, let $d_0 d_1 d_2 \cdots$ be the run of $\mathcal{D}$ on $w$, and let $p_r \triangleq p(d_{r+1})$ and $\tilde{p}_r \triangleq \tilde{p}(d_r, \sigma_r)$ be the original and modified priority sequences. Note that $\tilde{p}_r$ differs from $p_r$ **only** when $d_r$ is non-sink and $p_r = 2n - 1$, in which case $\tilde{p}_r = 2|N_{d_r}| - 1$ is **odd** and $< 2n - 1$.

- **If $w \in L(\mathcal{D})$:** Let $m \triangleq \min(\inf(p_r)) = 2j$ be even, with $0 \le j \le n - 1$. Pick $r_0$ such that $p_r \ge 2j$ for all $r \ge r_0$, and $d_r$ is non-sink for all $r \ge r_0$ (since $p_r$ would be $1$ forever at the sink).
  For every $r \ge r_0$, the transition $d_r \to d_{r+1}$ has $p_r \ge 2j$, which implies $e \ge j + 2$! (Check: if $e = 1$, $p_r = 1$ so $d_{r+1}$ is sink; if $2 \le e \le j + 1$, then either $e \le f$ giving $p_r = 2e - 3 \le 2j - 1 < 2j$, or $f < e$ giving $p_r = 2f - 2 \le 2e - 4 \le 2j - 2 < 2j$, both impossible!)
  Since $e \ge j + 2$ for all $r \ge r_0$, **no node with name in $\{1, \dots, j + 1\}$ is ever removed** for $r \ge r_0$. Because $p_r = 2j$ occurs infinitely often, pick $r_1 \ge r_0$ with $p_{r_1} = 2j$. At $r_1$, we have $f = j + 1$ and $e \ge j + 2$, so node $j + 1$ exists and survives into $d_{r_1 + 1}$, hence $|N_{d_{r_1 + 1}}| \ge j + 1$ (since surviving names are compacted consecutively into $\{1, \dots, |N_{d_{r_1 + 1}}|\}$). By induction, for all $r \ge r_1 + 1$, since no node in $\{1, \dots, j + 1\}$ is ever removed, we have **$|N_{d_r}| \ge j + 1$**!
  Therefore, for every $r \ge r_1 + 1$ where $\tilde{p}_r \neq p_r$, we have $\tilde{p}_r = 2|N_{d_r}| - 1 \ge 2(j + 1) - 1 = 2j + 1 > 2j$! And whenever $\tilde{p}_r = p_r$, we have $\tilde{p}_r \ge 2j$ (and $\tilde{p}_r = p_r = 2j$ still occurs infinitely often!). Hence $\min(\inf(\tilde{p}_r)) = 2j$ is even, so $w \in L(\widetilde{\mathcal{D}})$!

- **If $w \notin L(\mathcal{D})$:** Let $m \triangleq \min(\inf(p_r)) = 2j + 1$ be odd, with $0 \le j \le n - 1$. Pick $r_0$ such that $p_r \ge 2j + 1$ for all $r \ge r_0$. Since $\tilde{p}_r$ only modifies transitions with $p_r = 2n - 1$ to odd values $< 2n - 1$:
  - no even priority $\le 2j$ can occur for $r \ge r_0$ in $\tilde{p}_r$;
  - some odd priority $\le 2j + 1$ occurs infinitely often in $\tilde{p}_r$ (if $p_r = 2j + 1$ is unmodified, it stays $2j + 1$; if $2j + 1 = 2n - 1$, every modified $\tilde{p}_r$ is odd and $< 2n - 1$, so by finiteness some odd priority $< 2n - 1$ occurs infinitely often!).
  Therefore $\min(\inf(\tilde{p}_r))$ is odd (and $\le 2j + 1$), so $w \notin L(\widetilde{\mathcal{D}})$!

Finally, converting $\widetilde{\mathcal{D}}$ from transition-parity to state-parity simply replaces each state $d$ by pairs $(d, c) \in D \times \{0, \dots, 2n - 2\}$ with priority $c$, preserving the exact same $2n - 1$ priorities $\{0, \dots, 2n - 2\}$ (and shifting by $+1$ / negating handles `min-odd`, `max-even`, `max-odd`). This completes the proof that $M(n) = 2n - 1$ for all $n \ge 2$ and $M(1) = 2$. $\blacksquare$
