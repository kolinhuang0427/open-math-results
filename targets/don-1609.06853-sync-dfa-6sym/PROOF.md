# Resolution of `don-1609.06853-sync-dfa-6sym`: $d(n, 6) \ge n^2 - 3n + 2$

- **Status:** Solved (affirmative answer).
- **Source problem:** M. de Bondt, H. Don, and H. Zantema, *"Slowly synchronizing automata with fixed alphabet size"*, `arXiv:1609.06853v5` (2017; published in *Information and Computation* **279** (2021), 104614, `doi:10.1016/j.ic.2020.104614`). See [TARGET.md](TARGET.md).
- **Verbatim open question (`paper.tex`, Section 3, line 418, following `theorem:alphabet345`):**
  > *"An open question is if sequences of automata with synchronization length above $n^2-4n+O(1)$ and at least $6$ symbols exist."*
- **Verification script:** [verify.py](verify.py) (AST-strict, zero-float, zero-division, stdlib-only Python verifier; `RC=0` under `.venv/bin/python -B -W error -u`).

---

## Main Result

Recall from de Bondt–Don–Zantema (`paper.tex`, Section 2) that a finite deterministic automaton (DFA) $\mathcal{A} = (Q, \Sigma, \delta)$ is *basic* if the state transformations $q \mapsto \delta(q, x)$ ($x \in \Sigma$) are pairwise distinct and none is the identity map on $Q$. Following the paper, we write transitions on the right: $q\varepsilon = q$ and $q(wx) = \delta(qw, x)$, and $Sw = \{qw : q \in S\}$ for $S \subseteq Q$. A word $w \in \Sigma^*$ is *synchronizing* if $|Qw| = 1$, and the *synchronization length* (reset threshold) $\mathrm{rt}(\mathcal{A})$ is the minimum length of a synchronizing word for $\mathcal{A}$. For $n \ge 2$ and $1 \le k \le n^n - 1$, $d(n, k)$ denotes the maximum of $\mathrm{rt}(\mathcal{A})$ over all synchronizing basic $n$-state DFAs $\mathcal{A}$ with $|\Sigma| = k$.

**Theorem 1.** *For every integer $n \ge 3$, there exists a strongly connected, synchronizing, basic $n$-state DFA $\mathcal{A}_n$ over a $6$-letter alphabet $\Sigma$ with exact synchronization length*
$$\mathrm{rt}(\mathcal{A}_n) = n^2 - 3n + 2.$$
*In particular, $d(n, 6) \ge n^2 - 3n + 2$ for all $n \ge 3$, answering the open question of de Bondt, Don, and Zantema in the affirmative (since $n^2 - 3n + 2 - (n^2 - 4n + c) = n + 2 - c \to +\infty$ for every constant $c \in \mathbb{R}$).*

Notice this matches the lower bound $d(n, 5) \ge n^2 - 3n + 2$ of de Bondt–Don–Zantema (`theorem:alphabet345`) with one additional symbol, and lies a full linear term $n$ above $n^2 - 4n + O(1)$.

---

## Construction of $\mathcal{A}_n$

Fix an integer $n \ge 3$. Set $Q_n := \{0, 1, \dots, n - 1\}$ and $\Sigma := \{a, b_1, b_2, b_3, b_4, b_5\}$. Define the transitions $q \mapsto qx$ as follows:

- The symbol $a$ acts by $0a = 1$, $qa = q + 1$ for $1 \le q \le n - 2$, and $(n - 1)a = 1$.
- Each symbol $b_i$ ($i \in \{1, 2, 3, 4, 5\}$) fixes every state $q \in \{1, \dots, n - 2\}$ (i.e., $q b_i = q$), and acts on $0$ and $n - 1$ by the five non-identity maps from $\{0, n - 1\}$ into $\{0, 1, n - 1\}$ with $(n - 1)b_i \in \{0, n - 1\}$:

| Symbol $x$ | $q = 0$ | $1 \le q \le n - 2$ | $q = n - 1$ |
| :---: | :---: | :---: | :---: |
| $a$ | $1$ | $q + 1$ | $1$ |
| $b_1$ | $1$ | $q$ | $0$ |
| $b_2$ | $0$ | $q$ | $0$ |
| $b_3$ | $1$ | $q$ | $n - 1$ |
| $b_4$ | $n - 1$ | $q$ | $0$ |
| $b_5$ | $n - 1$ | $q$ | $n - 1$ |

Intuitively, $C := \{1, \dots, n - 1\}$ carries Černý's $(n - 1)$-state automaton (with $a$ acting as the cycle $1 \mapsto 2 \mapsto \cdots \mapsto n - 1 \mapsto 1$), while state $0$ acts as a one-step buffer between $n - 1$ and $1$: no single symbol maps $n - 1$ directly to $1$ while fixing $\{1, \dots, n - 2\}$, so every merging step in $C$ requires passing through $0$ (two letters instead of one), raising $(n - 2)^2$ to $(n - 2)^2 + (n - 2) = n^2 - 3n + 2$ while all five non-identity rewirings $b_1, \dots, b_5$ keep $\{0, n - 1\}$ confined to the buffer transition.

---

## Proof of Theorem 1

### Lemma 1 (Basicness and strong connectivity)
*For every $n \ge 3$, $\mathcal{A}_n$ is a basic DFA with $|\Sigma| = 6$, and its underlying digraph is strongly connected.*

*Proof.* Since $n \ge 3$, the three states $0$, $1$, and $n - 1$ are pairwise distinct, and the range $1 \le q \le n - 2$ is nonempty (containing $q = 1$). The five ordered pairs $\bigl(0b_i, (n - 1)b_i\bigr)$ for $i = 1, 2, 3, 4, 5$ are
$$(1, 0), \quad (0, 0), \quad (1, n - 1), \quad (n - 1, 0), \quad (n - 1, n - 1).$$
Because $0, 1, n - 1$ are pairwise distinct, these five pairs are pairwise distinct, and none equals $(0, n - 1)$. Hence $b_1, b_2, b_3, b_4, b_5$ induce five pairwise distinct non-identity transformations of $Q_n$. For $a$, we have $1a = 2 \ne 1$ (since $1 \le n - 2$ implies $1a = 2$, which lies in $Q_n$ because $n \ge 3$), whereas $1b_i = 1$ for all $i \in \{1, \dots, 5\}$ and $1 \cdot \mathrm{id} = 1$. Thus $a$ is neither the identity nor equal to any $b_i$, so $\mathcal{A}_n$ is basic with six symbols. Finally,
$$0 \xrightarrow{a} 1 \xrightarrow{a} 2 \xrightarrow{a} \cdots \xrightarrow{a} n - 1 \xrightarrow{b_2} 0$$
is a directed Hamiltonian cycle in $\mathcal{A}_n$, so $\mathcal{A}_n$ is strongly connected. $\square$

---

### Lemma 2 (Upper bound: $\mathcal{A}_n$ is synchronizing and $\mathrm{rt}(\mathcal{A}_n) \le n^2 - 3n + 2$)
*For every $n \ge 3$, the words*
$$w_n := b_2 b_3 \bigl(a^{n-2} b_2 b_3\bigr)^{n-3} \qquad \text{and} \qquad w_n' := b_1^2 \bigl(a^{n-2} b_1^2\bigr)^{n-3}$$
*both have length $n^2 - 3n + 2$ and satisfy $Q_n w_n = Q_n w_n' = \{1\}$.*

*Proof.* First compute the length:
$$|w_n| = |w_n'| = 2 + (n - 3)\bigl((n - 2) + 2\bigr) = 2 + n(n - 3) = n^2 - 3n + 2.$$
(For $n = 3$, the exponent $n - 3 = 0$ gives $w_3 = b_2 b_3$ and $w_3' = b_1^2$ of length $2$.)

Next check that $b_2 b_3$ and $b_1^2$ induce the same map $b$ on $Q_n$:
- $0 b_2 b_3 = 0 b_3 = 1$ and $0 b_1^2 = 1 b_1 = 1$;
- $(n - 1) b_2 b_3 = 0 b_3 = 1$ and $(n - 1) b_1^2 = 0 b_1 = 1$;
- for $1 \le q \le n - 2$, $q b_2 b_3 = q b_3 = q$ and $q b_1^2 = q b_1 = q$.

Thus $Q_n b = \{1, \dots, n - 2\}$. On $C = \{1, \dots, n - 1\}$, $a$ acts as the $(n - 1)$-cycle $(1 \; 2 \; \cdots \; n - 1)$, so $a^{n-2}$ acts as its inverse: $1 a^{n-2} = n - 1$ and $q a^{n-2} = q - 1$ for $2 \le q \le n - 1$.

We prove by induction on $k \in \{1, \dots, n - 2\}$ that
$$Q_n b (a^{n-2} b)^{k-1} = \{1, \dots, n - 1 - k\}.$$
The base case $k = 1$ is $Q_n b = \{1, \dots, n - 2\}$ (verified above). Suppose the claim holds for some $k$ with $1 \le k \le n - 3$. Then $n - 1 - k \ge 2$, so
$$\{1, \dots, n - 1 - k\} a^{n-2} = \{n - 1\} \cup \{1, \dots, n - 2 - k\}.$$
Since $1 \le n - 2 - k \le n - 3$, the map $b$ sends $n - 1 \mapsto 1$ and fixes every element of $\{1, \dots, n - 2 - k\}$, which already contains $1$. Hence
$$\bigl(\{n - 1\} \cup \{1, \dots, n - 2 - k\}\bigr) b = \{1, \dots, n - 2 - k\} = \{1, \dots, n - 1 - (k + 1)\},$$
completing the induction. Setting $k = n - 2$ yields $Q_n w_n = Q_n w_n' = \{1\}$. $\square$

---

### Lemma 3 (Lower bound: $\mathrm{rt}(\mathcal{A}_n) \ge n^2 - 3n + 2$)
*For every $n \ge 3$ and every synchronizing word $w \in \Sigma^*$ of $\mathcal{A}_n$, we have $|w| \ge n^2 - 3n + 2$.*

*Proof.* Set $C := \{1, \dots, n - 1\}$ (so $|C| = n - 1 \ge 2$) and define two transformations $\alpha, \beta : C \to C$ by
$$q\alpha = \begin{cases} q + 1 & \text{if } 1 \le q \le n - 2, \\ 1 & \text{if } q = n - 1, \end{cases}
\qquad
q\beta = \begin{cases} q & \text{if } 1 \le q \le n - 2, \\ 1 & \text{if } q = n - 1. \end{cases}$$
Under the relabeling $\varphi : C \to \{1, \dots, n - 1\}$ given by $\varphi(q) = q + 1$ for $1 \le q \le n - 2$ and $\varphi(n - 1) = 1$, the DFA $\mathcal{C}_{n-1} := (C, \{\alpha, \beta\})$ is isomorphic to Černý's standard $(n - 1)$-state automaton (in which the cycle maps $j \mapsto j + 1$ for $j < n - 1$ and $n - 1 \mapsto 1$, while the second letter maps $1 \mapsto 2$ and fixes $2, \dots, n - 1$).

Define the projection $\pi : Q_n \to C$ by $\pi(0) := n - 1$ and $\pi(q) := q$ for all $q \in C$. We check the action of every symbol of $\Sigma$ on an arbitrary subset $S \subseteq Q_n$ under $\pi$:

1. **Action of $a$:** Pointwise, $\pi(0a) = \pi(1) = 1 = (n - 1)\alpha = \pi(0)\alpha$, $\pi((n - 1)a) = \pi(1) = 1 = \pi(n - 1)\alpha$, and for $1 \le q \le n - 2$, $\pi(qa) = \pi(q + 1) = q + 1 = \pi(q)\alpha$. Thus
   $$\pi(Sa) = \pi(S)\alpha \qquad \text{for all } S \subseteq Q_n.$$
2. **Action of $b_2, b_4, b_5$:** For each $i \in \{2, 4, 5\}$, we have $0b_i, (n - 1)b_i \in \{0, n - 1\}$, so $\pi(0b_i) = \pi((n - 1)b_i) = n - 1 = \pi(0) = \pi(n - 1)$, while $qb_i = q$ for $1 \le q \le n - 2$. Thus $\pi(qb_i) = \pi(q)$ for all $q \in Q_n$, and hence
   $$\pi(Sb_i) = \pi(S) \qquad \text{for all } S \subseteq Q_n \text{ and } i \in \{2, 4, 5\}.$$
3. **Action of $b_1, b_3$:** For each $i \in \{1, 3\}$, we have $\pi(0b_i) = \pi(1) = 1$, $\pi((n - 1)b_i) = n - 1$ (since $(n - 1)b_1 = 0$ and $(n - 1)b_3 = n - 1$), and $\pi(qb_i) = q$ for $1 \le q \le n - 2$. Writing $R := S \cap \{1, \dots, n - 2\}$, we obtain three exhaustive cases:
   - If $0 \notin S$, then $\pi(Sb_i) = R$ (if $n - 1 \notin S$) or $R \cup \{n - 1\}$ (if $n - 1 \in S$); in either subcase, $\pi(Sb_i) = \pi(S)$.
   - If $0 \in S$ and $n - 1 \in S$, then $\pi(S) = R \cup \{n - 1\}$ and $\pi(Sb_i) = R \cup \{1, n - 1\} = \pi(S) \cup \{1\} \supseteq \pi(S)$.
   - If $0 \in S$ and $n - 1 \notin S$, then $\pi(S) = R \cup \{n - 1\}$, so $\pi(S)\beta = R \cup \{1\} = R \cup \{\pi(0b_i)\} = \pi(Sb_i)$.

Now let $w = x_1 x_2 \cdots x_\ell \in \Sigma^*$ be any synchronizing word for $\mathcal{A}_n$ (clearly $\ell \ge 1$ since $|Q_n| = n \ge 3$). Set $S_0 := Q_n$ and $S_t := S_{t-1} x_t$ for $1 \le t \le \ell$, so $|S_\ell| = 1$. For each $t \in \{1, \dots, \ell\}$, define $y_t \in \{\alpha, \beta, \varepsilon\}$ (where $\varepsilon$ denotes the empty word) by
$$y_t := \begin{cases}
\alpha & \text{if } x_t = a, \\
\beta & \text{if } x_t \in \{b_1, b_3\},\; 0 \in S_{t-1},\; \text{and } n - 1 \notin S_{t-1}, \\
\varepsilon & \text{otherwise.}
\end{cases}$$

**Claim A.** *For every $t \in \{0, 1, \dots, \ell\}$, $C y_1 \cdots y_t \subseteq \pi(S_t)$.*

*Proof of Claim A.* For $t = 0$, $C\varepsilon = C = \pi(Q_n) = \pi(S_0)$. Assume $T := C y_1 \cdots y_{t-1} \subseteq \pi(S_{t-1})$ for some $t \ge 1$. Applying the appropriate case from (1)–(3) above and the monotonicity $T \subseteq \pi(S_{t-1}) \implies T\gamma \subseteq \pi(S_{t-1})\gamma$ for any $\gamma \in \{\alpha, \beta, \varepsilon\}$, we get $T y_t \subseteq \pi(S_{t-1}) y_t \subseteq \pi(S_{t-1} x_t) = \pi(S_t)$. $\square$

Let $u := y_1 y_2 \cdots y_\ell \in \{\alpha, \beta\}^*$, and let $|u|_\alpha$ and $|u|_\beta$ denote the numbers of indices $t \in \{1, \dots, \ell\}$ with $y_t = \alpha$ and $y_t = \beta$, respectively, so $|u| = |u|_\alpha + |u|_\beta$. By Claim A, $1 \le |Cu| \le |\pi(S_\ell)| \le |S_\ell| = 1$, so $u$ is a synchronizing word for $\mathcal{C}_{n-1}$.

**Claim B.** *For every $t \in \{1, \dots, \ell\}$ with $y_t = \beta$, we have $t \ge 2$ and $y_{t-1} = \varepsilon$.*

*Proof of Claim B.* Suppose $y_t = \beta$. By definition, $0 \in S_{t-1}$ and $n - 1 \notin S_{t-1}$. Since $n - 1 \in Q_n = S_0$, we cannot have $t = 1$, so $t \ge 2$ and $S_{t-1} = S_{t-2} x_{t-1}$.
- We cannot have $y_{t-1} = \alpha$, because then $x_{t-1} = a$ and $Q_n a = \{1, \dots, n - 1\}$ does not contain $0$, contradicting $0 \in S_{t-1}$.
- We cannot have $y_{t-1} = \beta$, because then $x_{t-1} \in \{b_1, b_3\}$ and $n - 1 \notin S_{t-2}$, so $S_{t-2} \subseteq \{0, 1, \dots, n - 2\}$. Yet for both $i \in \{1, 3\}$, we have $0b_i = 1$ and $qb_i = q$ for $1 \le q \le n - 2$, so $\{0, 1, \dots, n - 2\} b_i = \{1, \dots, n - 2\}$ does not contain $0$, again contradicting $0 \in S_{t-1}$.

Therefore $y_{t-1} = \varepsilon$. $\square$

Since $t \mapsto t - 1$ is injective, Claim B gives $\bigl|\{s \in \{1, \dots, \ell\} : y_s = \varepsilon\}\bigr| \ge |u|_\beta$. Consequently,
$$\ell = |u|_\alpha + |u|_\beta + \bigl|\{s \in \{1, \dots, \ell\} : y_s = \varepsilon\}\bigr| \ge |u| + |u|_\beta.$$

Finally, because $u$ synchronizes $\mathcal{C}_{n-1}$ (which is isomorphic to Černý's automaton on $n - 1 \ge 2$ states):
- $|u| \ge (n - 2)^2$ by Černý's theorem (Černý, 1964); and
- since $\alpha$ is a bijection on $C$ and $\beta$ identifies only $n - 1$ and $1$ (so $|T\beta| \ge |T| - 1$ for every $T \subseteq C$), reducing $|C| = n - 1$ to $|Cu| = 1$ requires $|u|_\beta \ge n - 2$.

Combining these yields
$$\ell \ge (n - 2)^2 + (n - 2) = (n - 2)(n - 1) = n^2 - 3n + 2.$$
Lemmas 1, 2, and 3 together establish Theorem 1. $\square$

---

## Immediate Corollaries and Remarks

1. **Sub-alphabets ($2 \le k \le 6$):** By Lemma 2 ($w_n' \in \{a, b_1\}^*$) and Lemma 3, every sub-automaton of $\mathcal{A}_n$ whose alphabet contains $\{a, b_1\}$ (hence all $16$ choices, spanning $k = 2, 3, 4, 5, 6$) is synchronizing with exact reset threshold $n^2 - 3n + 2$.
2. **Larger alphabets (plugging $k = 6$ into `theorem:dnk`):** Applying de Bondt–Don–Zantema's state-extension theorem (`theorem:dnk`, $d(n, (k + 1)n^m - 1) \ge d(n - m, k)$) to $\mathcal{A}_{n-m}$ with $k = 6$ yields
   $$d(n, 7n^m - 1) \ge (n - m - 1)(n - m - 2)$$
   for all $n \ge 3$ and $0 \le m \le n - 3$ (note $6 \le 3^3 - 1 = 26$). In particular, for $m = 1$ and $n \ge 4$, keeping the two extensions $\tilde{a}, \tilde{b}_1$ of $a, b_1$ that send the new state $n - 1$ to $1$ (so the whole state set enters $Q_{n-1}$ in one step and then synchronizes via $w_{n-1}'$) together with any $k - 2$ of the remaining $7n - 3$ non-identity extensions gives $d(n, k) \ge n^2 - 5n + 6$ for all $2 \le k \le 7n - 1$, extending the range $k \le 6n - 1$ noted in `paper.tex` (lines 422–428) to $k \in \{6n, \dots, 7n - 1\}$.
3. **Remaining alphabet-size question ($k \ge 7$):** Whether there exists a sequence of basic synchronizing DFAs with $|\Sigma| \ge 7$ and synchronization length strictly above $n^2 - 4n + O(1)$ remains open. (Adding a $7$th symbol to $\mathcal{A}_9$ in a targeted exploratory search of $1$-state edits and edits on $\{0, 1, 7, 8\}$ of $a$ and $\mathrm{id}$ dropped the synchronization length from $56$ to at most $50 = (9 - 2)^2 + 1$; not needed for the main theorem or above remarks.)

---

## References

- J. Černý, *"Poznámka k homogénnym experimentom s konečnými automatmi"*, *Matematicko-fyzikálny časopis, Slovensk. Akad. Vied* **14**(3) (1964), 208–216.
- M. de Bondt, H. Don, and H. Zantema, *"Slowly synchronizing automata with fixed alphabet size"*, `arXiv:1609.06853v5` (2017); published in *Information and Computation* **279** (2021), 104614, `doi:10.1016/j.ic.2020.104614`.
