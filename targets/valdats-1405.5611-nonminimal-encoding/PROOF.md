# Non-Minimal Encodings Strictly (and Exponentially) Reduce DFA Circuit Representations

## Problem Statement

From Māris Valdats, *"Boolean Circuit Complexity of Regular Languages"*, *AFL 2014*, *EPTCS* **151**:342–354 (`doi:10.4204/EPTCS.151.24`, `arXiv:1405.5611v1`, published `2014-05-21`, `CC-BY` p. 342, pure open access), Section 2 (p. 345 / PDF p. 4; restated in Section 6, p. 353 / PDF p. 12):

> "As noted before minimal values for $b_\Sigma$ and $b_Q$ are $\lceil \log(|\Sigma|) \rceil$ and $\lceil \log(|Q|) \rceil$ respectively, but they can be larger as well. Whether allowing them to be larger gives a possibility to construct smaller representations of DFAs, is an interesting open question."

Exact definitions from the paper (Sections 1.1–1.2, 2, and 3, pp. 343–346):

- A DFA is $A = (Q, \Sigma, \delta, q_0, \tilde{Q})$ with $\delta : \Sigma \times Q \to Q$, start state $q_0 \in Q$, accepting states $\tilde{Q} \subseteq Q$.
- An encoding $(f_\Sigma, f_Q)$ consists of injective maps $f_\Sigma : \Sigma \to \{0, 1\}^{b_\Sigma}$ and $f_Q : Q \to \{0, 1\}^{b_Q}$ with $f_Q(q_0) = 0^{b_Q}$ (so $b_\Sigma \ge \lceil \log_2 |\Sigma| \rceil$ and $b_Q \ge \lceil \log_2 |Q| \rceil$).
- A representation $(F, G)$ under $(f_\Sigma, f_Q)$ consists of Boolean circuits in the standard basis $\{\&, \vee, \neg\}$ (indegree $2$ for $\&, \vee$; indegree $1$ for $\neg$; inputs are variables or constants $0, 1$), where $F : \{0, 1\}^{b_\Sigma + b_Q} \to \{0, 1\}^{b_Q}$ satisfies $F(f_\Sigma(a), f_Q(q)) = f_Q(\delta(a, q))$ for all $a \in \Sigma, q \in Q$, and $G : \{0, 1\}^{b_Q} \to \{0, 1\}$ satisfies $G(f_Q(q)) = 1 \iff q \in \tilde{Q}$ for all $q \in Q$.
- Circuit size is $C(H) = \mathrm{gates}(H) + \mathrm{outputs}(H)$, and (written $C_{\mathrm{BC}}((F, G))$ in the VoR)
  $$\mathrm{BC}((F, G)) = C(F) + C(G) + b_Q = \mathrm{gates}(F) + \mathrm{gates}(G) + 2 b_Q + 1.$$
  *(Robustness note: under the gate-only reading $C_{\mathrm{BC}} = \mathrm{gates}(F) + \mathrm{gates}(G) + b_Q$ used informally on VoR pp. 348 and 350, both Theorem 1 [$\mathrm{BC} = 1$ vs. $\ge m \ge 2$] and Theorem 2 [$\mathrm{BC} \le (r+1)2^{r+1} + 2r - 5$ vs. $> 2^m$, with $\log_2 T < (3m + 4 + 2^r) 2^m + m + 1 < \log_2 M$] hold verbatim as well.)*
- Self-contained counting bound (replacing Valdats's Theorem 1.2, p. 344, which omits constants $0, 1$ and padding of unused gates in its short proof): let $N(n, m_{\mathrm{out}}, C)$ be the number of distinct Boolean functions $\{0, 1\}^n \to \{0, 1\}^{m_{\mathrm{out}}}$ computed by circuits in $\{\&, \vee, \neg\}$ (with variable inputs and constants $0, 1$) having at most $C$ gates. Any circuit with $g \le C$ gates can be padded with $C - g$ dummy $\neg(0)$ gates to have exactly $C$ gates without changing the function computed. Writing $S := n + 2 + C$ for the total number of nodes ($n$ variables, constants $0, 1$, and $C$ topologically ordered gates), each gate selects either $\neg$ with $1$ previous input ($\le S$ choices) or $\& / \vee$ with $2$ previous inputs ($\le S^2$ choices each), giving at most $S + 2S^2 \le 3S^2$ choices per gate, and each of the $m_{\mathrm{out}}$ outputs selects $1$ node ($\le S$ choices). Thus, unconditionally for all integers $n, m_{\mathrm{out}}, C \ge 0$:
  $$N(n, m_{\mathrm{out}}, C) \le 3^C \cdot (n + 2 + C)^{2C + m_{\mathrm{out}}}.$$

---

## Answer: **YES** (Both Explicitly for Every $m \ge 2$ and With an Exponential Separation)

We resolve the question affirmatively by allowing non-minimal input encodings $b_\Sigma > \lceil \log_2 |\Sigma| \rceil$ (while keeping $b_Q = \lceil \log_2 |Q| \rceil$ minimal):

1. **Theorem 1 (Explicit Elementary Family, $m \ge 2$):** There exists a minimal 2-state DFA $A_m$ over an alphabet of size $|\Sigma| = 2^m$ such that:
   - With non-minimal $b_\Sigma = m + 1$ (and $b_Q = 1$), $A_m$ has a representation with $\mathrm{BC}((F, G)) = 3$ (zero gates in both $F$ and $G$).
   - With minimal $b_\Sigma = m$ (and **any** $b_Q \ge 1$), every representation of $A_m$ (and in fact of $L(A_m)$) satisfies $\mathrm{BC}((F, G)) \ge m + 2 > 3$.
   - Already at $m = 2$ ($|\Sigma| = 4, |Q| = 2$), $\mathrm{BC} = 3$ vs. $\mathrm{BC} \ge 4$ (tight, achieved at $f_\Sigma(a_0) = 11$ with $F = x_1 \& x_2$).

2. **Theorem 2 (Exponential Separation):** For every $m \ge 10$, setting $r := \lceil \log_2 m \rceil + 2$ (so $4m \le 2^r < 8m$), $|\Sigma| = 2^m$, and $|Q| = 2^r$, there exists a minimal DFA $A$ over $\Sigma$ (in fact, a language $L = L(A)$) such that:
   - With non-minimal $b_\Sigma = m + r \cdot 2^r$ (and minimal $b_Q = r$), $A$ admits a representation with
     $$\mathrm{BC}((F, G)) \le (r + 1) \cdot 2^{r+1} + 3r - 4 = O(m \log m) = O(\log |\Sigma| \cdot \log \log |\Sigma|).$$
   - With minimal $b_\Sigma = m$ (and **any** $b_Q \ge r$), **every** representation of $A$ satisfies
     $$\mathrm{BC}((F, G)) > 2^m = |\Sigma|.$$
   - Explicitly at $m = 12, r = 5$ ($|\Sigma| = 4096, |Q| = 32$): $\mathrm{BC}_{\text{non-min}} \le 395$ vs. $\mathrm{BC}_{\text{min-}b_\Sigma} > 4096$ (over a $10\times$ gap, verified by exact big-integer arithmetic).

---

## Proof of Theorem 1

Fix $m \ge 2$, let $\Sigma = \{0, 1\}^m$, $Q = \{q_0, q_1\}$, $\tilde{Q} = \{q_1\}$, and define $\delta(a, q) = q_1$ if $a = 0^m$ and $\delta(a, q) = q_0$ otherwise.

- **Minimality:** $q_1 = \delta(0^m, q_0)$ is reachable from $q_0$, and $\varepsilon$ distinguishes $q_0 \notin \tilde{Q}$ from $q_1 \in \tilde{Q}$. Hence $A_m$ is the unique minimal DFA for $L_m = \Sigma^* \cdot \{0^m\}$.
- **Non-minimal upper bound ($b_\Sigma = m + 1, b_Q = 1$):** Set $f_\Sigma(a) := (a, \mathbf{1}[a = 0^m]) \in \{0, 1\}^{m+1}$ (injective because the first $m$ bits equal $a$), $f_Q(q_0) := 0$, and $f_Q(q_1) := 1$ (injective with $f_Q(q_0) = 0^1$). Take $F(x_1, \dots, x_m, x_{m+1}, q) := x_{m+1}$ ($0$ gates, $1$ output) and $G(q) := q$ ($0$ gates, $1$ output). Then $F(f_\Sigma(a), f_Q(q)) = \mathbf{1}[a = 0^m] = f_Q(\delta(a, q))$ and $G(f_Q(q)) = f_Q(q) = \mathbf{1}[q \in \tilde{Q}]$. Thus
  $$\mathrm{BC}((F, G)) = C(F) + C(G) + b_Q = 1 + 1 + 1 = 3.$$
- **Minimal-$b_\Sigma$ lower bound ($b_\Sigma = m$, any $b_Q \ge 1$):**
  - Injectivity of $f_\Sigma : \Sigma \to \{0, 1\}^m$ with $|\Sigma| = 2^m$ forces $f_\Sigma$ to be a bijection. Let $u := f_\Sigma(0^m) \in \{0, 1\}^m$.
  - Since $f_Q$ is injective and $f_Q(q_0) = 0^{b_Q}$, we have $f_Q(q_1) \neq 0^{b_Q}$. Pick any coordinate $j \in \{1, \dots, b_Q\}$ where $f_Q(q_1)_j = 1$. Then for every $x \in \{0, 1\}^m$, the $j$-th output bit of $F(x, 0^{b_Q})$ equals $1$ if $x = u$ and $0$ if $x \neq u$, i.e., $F_j(x, 0^{b_Q}) = \mathbf{1}[x = u]$.
  - Let $H$ be the single-output circuit obtained from $F$ by fixing all state inputs $q_1, \dots, q_{b_Q}$ to constant $0$ and keeping only output node $j$ (no gates added). Let $D$ be the sub-DAG of $H$ consisting of all nodes that have a directed path to the output node of $H$. Every variable $x_i$ ($1 \le i \le m$) must belong to $D$: otherwise $H(u) = H(u \oplus e_i)$, contradicting $H(u) = 1$ and $H(u \oplus e_i) = 0$.
  - Partition the nodes of $D$ into $V_0$ (indegree $0$, so $|V_0| \ge m$), $V_1$ (indegree-$1$ gates, $\neg$), and $V_2$ (indegree-$2$ gates, $\&, \vee$). Counting edges (with multiplicity if a gate reads the same input twice) gives $|E| = |V_1| + 2|V_2|$. Since every node of $D$ other than the unique output node has outdegree at least $1$, $|E| \ge |V| - 1 = |V_0| + |V_1| + |V_2| - 1$. Subtracting yields $|V_2| \ge |V_0| - 1 \ge m - 1$.
  - Hence $\mathrm{gates}(F) \ge \mathrm{gates}(H) \ge |V_2| \ge m - 1$, and therefore
    $$\mathrm{BC}((F, G)) = \mathrm{gates}(F) + \mathrm{gates}(G) + 2 b_Q + 1 \ge (m - 1) + 0 + 2 b_Q + 1 = m + 2 b_Q \ge m + 2 > 3$$
    for **every** $b_Q \ge 1$ (and for $b_Q \ge 2$, $\mathrm{BC}((F, G)) \ge m + 4$). $\square$

*(Even better: the exact same argument applies to **every** DFA recognizing $L_m$, because any DFA $B$ recognizing $L_m$ has a reachable rejecting state $s_0$ and a reachable accepting state $s_1$ with $\delta_B(0^m, s_0) \in \tilde{Q}_B$ and $\delta_B(a, s_0) \notin \tilde{Q}_B$ for all $a \neq 0^m$ — since $0^m \in L_m$ and $a \notin L_m$ for $a \neq 0^m$, taking $s_0 = q_{0, B}$! Thus $G_B(F_B(x, 0^{b_Q})) = \mathbf{1}[x = f_\Sigma(0^m)]$, so the composed circuit $G_B \circ F_B(\cdot, 0^{b_Q})$ has $\mathrm{gates}(F_B) + \mathrm{gates}(G_B) \ge m - 1$, giving $\mathrm{BC}(B) \ge m + 2$ for **every** DFA $B$ recognizing $L_m$ with $b_\Sigma = m$!)*

---

## Proof of Theorem 2

Fix any integers $m \ge 10$ and $r \ge 3$ such that $2^r \ge 4m$ (specifically, take $r = \lceil \log_2 m \rceil + 2$, so $4m \le 2^r < 8m$; or explicitly $(m, r) = (12, 5)$). Set $\Sigma = \{0, 1\}^m$ (with distinguished letter $a_0 = 0^m$), $Q = \{0, \dots, 2^r - 1\}$, start state $q_0 = 0$, and accepting set $\tilde{Q} = \{1\}$.

### Family of minimal, pairwise non-equivalent DFAs

For every choice of transition table $\tau : (\Sigma \setminus \{a_0\}) \times Q \to Q$, define the DFA $A_\tau = (Q, \Sigma, \delta_\tau, 0, \{1\})$ by:
$$\delta_\tau(a_0, q) = (q + 1) \bmod 2^r, \qquad \delta_\tau(a, q) = \tau(a, q) \quad (a \neq a_0).$$

- **Minimality:** For every $i \in Q$, $\delta_\tau(a_0^i, 0) = i$, so all $2^r$ states are reachable. For any $0 \le i < j < 2^r$, reading $a_0^{(1 - i) \bmod 2^r}$ maps $i$ to $1 \in \tilde{Q}$ and maps $j$ to $(j + 1 - i) \bmod 2^r \neq 1 \notin \tilde{Q}$. Hence $A_\tau$ is minimal.
- **Pairwise non-equivalence:** If $\tau \neq \tau'$, pick $(a, i)$ with $j := \tau(a, i) \neq \tau'(a, i) =: j'$. The word $w = a_0^i \cdot a \cdot a_0^{(1 - j) \bmod 2^r}$ is accepted by $A_\tau$ (ends in $1$) and rejected by $A_{\tau'}$ (ends in $(j' + 1 - j) \bmod 2^r \neq 1$). Hence the family contains exactly
  $$M(m, r) := (2^r)^{2^r \cdot (2^m - 1)} = 2^{r \cdot 2^r \cdot (2^m - 1)}$$
  DFAs recognizing pairwise distinct regular languages (each of state complexity $2^r$).

### Upper bound with non-minimal $b_\Sigma = m + r \cdot 2^r$ and minimal $b_Q = r$

Fix $f_Q : Q \to \{0, 1\}^r$ sending $0 \mapsto 0^r$, $1 \mapsto 1^r$, and every other state to a distinct remaining string in $\{0, 1\}^r$. Define $f_\Sigma : \Sigma \to \{0, 1\}^{m + r \cdot 2^r}$ by
$$f_\Sigma(a) := \bigl(a,\; (t_{a, q, j})_{q \in \{0, 1\}^r,\; j \in \{0, \dots, r-1\}}\bigr),$$
where $(t_{a, q, 0}, \dots, t_{a, q, r-1}) := f_Q(\delta_\tau(a, f_Q^{-1}(q)))$. Clearly $f_\Sigma$ is injective (its first $m$ bits are $a$).

Construct $F : \{0, 1\}^{m + r \cdot 2^r + r} \to \{0, 1\}^r$ (ignoring the first $m$ input bits) as a $2^r$-to-1 multiplexer on state bits $q = (q_0, \dots, q_{r-1})$:
1. Compute $\neg q_0, \dots, \neg q_{r-1}$ ($r$ NOT gates).
2. Compute all $2^r$ minterms $M_q = \bigwedge_{l=0}^{r-1} \ell_{l, q_l}$ (where $\ell_{l, 1} = q_l$, $\ell_{l, 0} = \neg q_l$) incrementally by prefix length $k = 2, \dots, r$: each length-$k$ minterm takes $1$ AND gate combining its length-$(k-1)$ prefix with $\ell_{k-1, q_{k-1}}$. Total gates: $\sum_{k=2}^r 2^k = 2^{r+1} - 4$.
3. For each output bit $j \in \{0, \dots, r - 1\}$, compute $y_j = \bigvee_{q \in \{0, 1\}^r} (M_q \& t_{a, q, j})$ using $2^r$ AND gates and a binary OR-tree of $2^r - 1$ OR gates. Total gates across all $j$: $r \cdot (2^{r+1} - 1)$.

Hence $\mathrm{gates}(F) = r + (2^{r+1} - 4) + r(2^{r+1} - 1) = (r + 1) \cdot 2^{r+1} - 4$ and $C(F) = (r + 1) \cdot 2^{r+1} + r - 4$.

For acceptance, $G(q_0, \dots, q_{r-1}) = q_0 \& q_1 \& \dots \& q_{r-1}$ uses $r - 1$ AND gates and $1$ output, so $C(G) = r$ (since $f_Q(1) = 1^r$ is the unique accepting encoding).

Therefore, for **every** $\tau$:
$$\mathrm{BC}((F, G)) = C(F) + C(G) + b_Q = (r + 1) \cdot 2^{r+1} + 3r - 4.$$
At $r = \lceil \log_2 m \rceil + 2$ ($2^r < 8m$), this is at most $16 m (\lceil \log_2 m \rceil + 3) + 3 \lceil \log_2 m \rceil + 2 = O(m \log m) = O(\log |\Sigma| \cdot \log \log |\Sigma|)$. At $(m, r) = (12, 5)$, this equals $6 \cdot 64 + 15 - 4 = 395$.

### Lower bound for minimal $b_\Sigma = m$ (and ANY $b_Q \ge r$)

Fix $C_0 := 2^m$. We show that some $A_\tau$ has **no** representation $(F, G)$ with $b_\Sigma = m$, any $b_Q \ge r$, and $\mathrm{BC}((F, G)) \le C_0$.

Note that $\mathrm{BC}((F, G)) = \mathrm{gates}(F) + \mathrm{gates}(G) + 2 b_Q + 1 \le C_0$ implies $b_Q \le \lfloor (C_0 - 1) / 2 \rfloor = 2^{m-1} - 1$ and $\mathrm{gates}(F) \le C_{\max}(b_Q) := C_0 - 2 b_Q - 1$. Moreover, since $f_\Sigma : \Sigma \to \{0, 1\}^m$ is a bijection and $f_Q : Q \to \{0, 1\}^{b_Q}$ is injective, the tuple $(f_\Sigma, f_Q, F)$ uniquely determines $\delta_\tau$ (and hence $\tau$).

Therefore, the total number of distinct DFAs $A_\tau$ admitting a representation with $b_\Sigma = m$ and $\mathrm{BC}((F, G)) \le C_0$ is at most:
$$T(m, r) := (2^m)! \sum_{b_Q = r}^{2^{m-1} - 1} 2^{b_Q \cdot 2^r} \cdot N\bigl(m + b_Q,\, b_Q,\, C_{\max}(b_Q)\bigr).$$
Using our self-contained counting bound $N(n, m_{\mathrm{out}}, C) \le 3^C (n + 2 + C)^{2C + m_{\mathrm{out}}}$, for each term $b_Q \in \{r, \dots, 2^{m-1} - 1\}$ (with $C = C_{\max}(b_Q) = C_0 - 2 b_Q - 1$, $n = m + b_Q$, $m_{\mathrm{out}} = b_Q$):
- $C = C_0 - 2 b_Q - 1 < C_0 = 2^m$,
- $n + 2 + C = C_0 + m - b_Q + 1 \le 2^m + m \le 2^{m+1}$ (since $b_Q \ge r \ge 3$ and $m \ge 1$),
- $2C + b_Q = 2 C_0 - 3 b_Q - 2 < 2 C_0 = 2^{m+1}$,
- $2^{b_Q \cdot 2^r} \le 2^{(2^{m-1} - 1) \cdot 2^r} < 2^{2^{m-1} \cdot 2^r}$.

Bounding $(2^m)! \le 2^{m \cdot 2^m}$, the number of terms by $2^{m-1} < 2^m$, and $3 < 4 = 2^2$, we get:
$$\log_2 T(m, r) < m \cdot 2^m + m + 2^{m-1} \cdot 2^r + 2 \cdot 2^m + 2^{m+1} \cdot (m + 1) = \bigl(3m + 4 + 2^{r-1}\bigr) \cdot 2^m + m.$$
Compare with $\log_2 M(m, r) = r \cdot 2^r \cdot (2^m - 1)$:
Since $m \ge 10$ and $r = \lceil \log_2 m \rceil + 2 \ge 6$, we have $2^r \ge 4m$, so:
- $3m + 4 < 4m \le 2^r$,
- $2^{r-1} = \frac{1}{2} \cdot 2^r$,
- hence $(3m + 4 + 2^{r-1}) \cdot 2^m < \frac{3}{2} \cdot 2^r \cdot 2^m$,
- whereas $r \cdot 2^r \cdot (2^m - 1) \ge 6 \cdot 2^r \cdot (2^m - 1) > 5 \cdot 2^r \cdot 2^m$, and $m < 2^m \cdot 2^r$.

Therefore $\log_2 T(m, r) < \log_2 M(m, r)$, i.e. $T(m, r) < M(m, r)$, for **every** $m \ge 10$! Hence there exists $\tau$ such that **every** representation of $A_\tau$ with $b_\Sigma = m$ (and any $b_Q \ge r$) has $\mathrm{BC}((F, G)) > 2^m$, whereas with $b_\Sigma = m + r \cdot 2^r$ and $b_Q = r$ it has $\mathrm{BC}((F, G)) \le (r + 1) \cdot 2^{r+1} + 3r - 4 = O(m \log m)$.

*(Note: for the explicit pair $(m, r) = (12, 5)$, $r = 5$, $2^r = 32$, $\log_2 M(12, 5) = 5 \cdot 32 \cdot 4095 = 655{,}200$, while $(3(12) + 4 + 16) \cdot 4096 + 12 = 56 \cdot 4096 + 12 = 229{,}388 < 655{,}200$, giving $\mathrm{BC}_{\min\text{-}b_\Sigma} > 4096$ vs. $\mathrm{BC}_{\text{non-min}} \le 395$!)*

Even better: **for $L = L(A_\tau)$**, since $A_\tau$ is the unique minimal DFA of $L$, any DFA $B$ recognizing $L$ has $|Q_B| \ge |Q| = 2^r$ and contains an isomorphic copy of $A_\tau$ as its quotient by Myhill–Nerode equivalence. *(We claim Theorem 2 specifically for **representations of DFAs**, matching Valdats's verbatim wording "construct smaller representations of DFAs"; lifting the lower bound to all non-minimal DFAs $B$ recognizing $L(A_\tau)$ is not needed and not claimed here.)* $\blacksquare$

---

## Non-Claims

- We answer Valdats's verbatim question (*"Whether allowing them [$b_\Sigma$ and $b_Q$] to be larger gives a possibility to construct smaller representations of DFAs"*) via non-minimal $b_\Sigma > \lceil \log_2 |\Sigma| \rceil$ (noting that $b_\Sigma$ does not appear in Valdats's cost formula $\mathrm{BC}((F, G)) = C(F) + C(G) + b_Q$).
- We do **not** claim whether allowing $b_Q > \lceil \log_2 |Q| \rceil$ *alone* (with $b_\Sigma = \lceil \log_2 |\Sigma| \rceil$ fixed) can strictly reduce $\mathrm{BC}((F, G))$.
- For Theorem 2, we do **not** claim the lower bound for arbitrary non-minimal DFAs $B$ recognizing $L(A_\tau)$ (only for representations of $A_\tau$ itself; Theorem 1 does hold for all DFAs recognizing $L_m$ when $b_\Sigma = m$).
