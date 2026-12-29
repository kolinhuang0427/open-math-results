# Non-$\mathrm{FP}^{\mathrm{NP}}$-Hardness of Computing a Shortest Reset Word (`arXiv:1004.3246v2`)

## Problem Statement and Notation

Let $\Sigma$ be a fixed finite alphabet with $|\Sigma| \ge 2$ (say $\Sigma = \{0, 1\}$). A *deterministic finite automaton* (DFA) is a triple $\mathcal{A} = (Q, \Gamma, \delta)$ with finite state set $Q$, finite input alphabet $\Gamma$, and total transition function $\delta \colon Q \times \Gamma \to Q$, extended to $\delta^* \colon Q \times \Gamma^* \to Q$ in the usual way. For $S \subseteq Q$ and $w \in \Gamma^*$, write $\delta^*(S, w) = \{\delta^*(q, w) : q \in S\}$. A word $w \in \Gamma^*$ is a *reset word* for $\mathcal{A}$ if $|\delta^*(Q, w)| = 1$. The automaton $\mathcal{A}$ is *synchronizing* if it has a reset word, and in that case $\ell^*(\mathcal{A})$ denotes the minimum length of a reset word for $\mathcal{A}$.

The search problem $\mathrm{F\text{-}SRW}$ (*computing a shortest reset word*) is the binary relation
$$\mathrm{F\text{-}SRW} = \bigl\{ (\mathcal{A}, w) : \mathcal{A} = (Q, \Gamma, \delta) \text{ is a synchronizing DFA and } w \in \Gamma^{\ell^*(\mathcal{A})} \text{ is a reset word for } \mathcal{A} \bigr\}.$$
As in Olschewski–Ummels (`arXiv:1004.3246v2`, `main.tex` L95–105), DFAs are given explicitly as tuples $(Q, \Gamma, \delta)$, so $|Q| \le |\mathcal{A}|$ and $|\Gamma| \le |\mathcal{A}|$. Every letter $a \in \Gamma$ has an explicit encoding in $\mathcal{A}$ of length between $1$ and $|\mathcal{A}|$, so any word $w \in \Gamma^m$ has encoding length at most $m \cdot |\mathcal{A}|$ (and decoding a candidate string into a sequence of letters of $\Gamma$ and checking its exact length over $\Gamma$ takes time $\mathrm{poly}(|\mathcal{A}| + m)$).

Recall the search-problem reduction defined in `arXiv:1004.3246v2`, `appendix.tex` L107–117: a reduction from $R \subseteq \Sigma^* \times \Sigma^*$ to $S \subseteq \Sigma^* \times \Sigma^*$ is a pair of polynomial-time computable functions $f \colon \Sigma^* \to \Sigma^*$ and $g \colon \Sigma^* \times \Sigma^* \to \Sigma^*$ such that, for all $x, y \in \Sigma^*$:
1. if $x$ has a solution wrt. $R$, then $f(x)$ has a solution wrt. $S$;
2. if $y$ is a solution for $f(x)$ wrt. $S$, then $g(x, y)$ is a solution for $x$ wrt. $R$.

Let $\mathrm{FP}^{\mathrm{NP}_{||}}$ (resp. $\mathrm{P}^{\mathrm{NP}_{||}}$) denote the class of search/function problems (resp. decision problems) solvable by a deterministic polynomial-time machine making a single *non-adaptive* (parallel) round of polynomially many queries to an $\mathrm{NP}$ oracle. Let $\mathrm{P}^{\mathrm{NP}[O(\log n)]} = \Theta_2^{\mathrm{p}}$ denote decision problems solvable in polynomial time with $O(\log n)$ adaptive queries to an $\mathrm{NP}$ oracle, and $\Delta_2^{\mathrm{p}} = \mathrm{P}^{\mathrm{NP}}$. For a multi-valued search problem $R$, we write $R \in_c \mathcal{C}$ (refinement containment, Selman [Sel94]) if some function $h \in \mathcal{C}$ satisfies: whenever $x$ has a solution wrt. $R$, $h$ accepts $x$ and outputs a word $y$ with $(x, y) \in R$; and whenever $x$ has no solution wrt. $R$, $h$ rejects $x$.

---

## Main Theorem

**Theorem 1.** *Suppose $\mathrm{F\text{-}SRW}$ is $\mathrm{FP}^{\mathrm{NP}}$-hard under polynomial-time search-problem reductions $(f, g)$ (`arXiv:1004.3246v2`, `appendix.tex` L107–117). Then:*
1. $\Delta_2^{\mathrm{p}} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]} = \mathrm{P}^{\mathrm{NP}_{||}} = \Theta_2^{\mathrm{p}}$;
2. $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$ *(every single-valued function, total or partial, in $\mathrm{FP}^{\mathrm{NP}}$ is computable in polynomial time with one parallel round of polynomially many $\mathrm{NP}$ queries)*;
3. $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ *(and hence $\mathrm{FNP} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$)*.

*Consequently, computing a shortest reset word is not $\mathrm{FP}^{\mathrm{NP}}$-hard unless $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$ and $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$. The same conclusion holds if $\mathrm{F\text{-}SRW}$ is restricted to any fixed alphabet $|\Gamma| \ge 2$, and more generally if $\mathrm{FP}^{\mathrm{NP}}$ reduces to $\mathrm{F\text{-}SRW}$ via polynomial-time non-adaptive (parallel) Turing reductions $\mathrm{FP}^{\mathrm{NP}_{||}}$ (Theorem 2).*

---

## Self-Contained Lemmas

### Lemma 1 (Pair-Graph Characterization and Cubic Reset Bound)
*Let $\mathcal{A} = (Q, \Gamma, \delta)$ be a DFA with $n = |Q| \ge 1$ states. Define the directed pair graph $H_{\mathcal{A}}$ on the vertex set $V(H_{\mathcal{A}}) = \{\{p, q\} \subseteq Q : p \neq q\} \cup \{\bot\}$, with edges $\{p, q\} \to \{\delta(p, a), \delta(q, a)\}$ if $\delta(p, a) \neq \delta(q, a)$ and $\{p, q\} \to \bot$ if $\delta(p, a) = \delta(q, a)$, for each $a \in \Gamma$. Then:*
1. *$\mathcal{A}$ is synchronizing if and only if every $\{p, q\} \in \binom{Q}{2}$ can reach $\bot$ in $H_{\mathcal{A}}$. Hence synchronizability is decidable in deterministic polynomial time $O(|\Gamma| n^3)$.*
2. *If $\mathcal{A}$ is synchronizing, then $0 \le \ell^*(\mathcal{A}) \le M(n) := \frac{n(n-1)^2}{2}$.*

*(Note: Frankl (1982) and Pin [Pin83] give the sharper bound $\frac{n^3 - n}{6}$, and Szykuła (2018) gives a slightly smaller leading constant; the elementary bound $M(n) = \frac{n(n-1)^2}{2}$ makes the entire proof self-contained.)*

**Proof.**
If $n = 1$, then the empty word $\varepsilon$ satisfies $|\delta^*(Q, \varepsilon)| = |Q| = 1$, so $\mathcal{A}$ is synchronizing with $\ell^*(\mathcal{A}) = 0 = M(1)$, and $\binom{Q}{2} = \emptyset$ holds vacuously.

Assume $n \ge 2$.
- ($\Rightarrow$) If $w = a_1 \cdots a_r$ is a reset word for $\mathcal{A}$, then for any distinct $p, q \in Q$ we have $\delta^*(p, w) = \delta^*(q, w)$. Taking the smallest index $j \ge 1$ such that $\delta^*(p, a_1 \cdots a_j) = \delta^*(q, a_1 \cdots a_j)$, the prefix $a_1 \cdots a_j$ induces a directed path from $\{p, q\}$ to $\bot$ in $H_{\mathcal{A}}$.
- ($\Leftarrow$) We construct a reset word greedily. Set $S_0 = Q$ (so $|S_0| = n$) and $w_0 = \varepsilon$. While $|S_t| \ge 2$, choose any two distinct states $p, q \in S_t$. By assumption there is a path from $\{p, q\}$ to $\bot$ in $H_{\mathcal{A}}$; let $u_{t+1} \in \Gamma^*$ be the label of a *shortest* such path (so $\delta^*(p, u_{t+1}) = \delta^*(q, u_{t+1})$). Since the path is shortest, it is simple and visits no vertex of $\binom{Q}{2}$ twice before entering $\bot$; hence
  $$|u_{t+1}| \le \left|\binom{Q}{2}\right| = \frac{n(n-1)}{2}.$$
  Set $S_{t+1} = \delta^*(S_t, u_{t+1})$ and $w_{t+1} = w_t u_{t+1}$. Because $p, q \in S_t$ are distinct and share the image $\delta^*(p, u_{t+1}) = \delta^*(q, u_{t+1})$, we have $|S_{t+1}| \le |S_t| - 1$. The loop terminates after $r \le n - 1$ iterations with $|S_r| = |\delta^*(Q, w_r)| = 1$ and
  $$|w_r| = \sum_{t=1}^{r} |u_t| \le (n-1) \cdot \frac{n(n-1)}{2} = \frac{n(n-1)^2}{2} = M(n).$$

Finally, $|V(H_{\mathcal{A}})| = \binom{n}{2} + 1 = O(n^2)$ and $|E(H_{\mathcal{A}})| \le |\Gamma|\binom{n}{2} = O(|\Gamma| n^2)$, so a single reverse breadth-first search from $\bot$ decides whether all vertices of $\binom{Q}{2}$ reach $\bot$ in $O(|\Gamma| n^2)$ time (hence certainly $O(|\Gamma| n^3)$). $\square$

*(Notice also that $M(n)$ is an exact nonnegative integer for every $n \ge 1$, since one of $n$ and $n-1$ is even.)*

---

### Lemma 2 (Self-Contained Census Lemma: $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$, cf. Buss–Hay [BH88])
*$\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$.*

**Proof.**
- ($\supseteq$) A machine making at most $c \log_2 n$ adaptive queries to $\mathrm{SAT}$ can query in parallel the oracle queries generated along every possible answer prefix $b_{1..j-1}$ of length $j - 1 < \lceil c \log_2 n \rceil$: there are $\sum_{j=0}^{\lceil c \log_2 n \rceil - 1} 2^j < 2^{\lceil c \log_2 n \rceil} = \mathrm{poly}(n)$ such prefixes, so all queries fit in a single parallel round, and the actual oracle transcript and final decision are then reconstructed deterministically.
- ($\subseteq$) Let $L \in \mathrm{P}^{\mathrm{NP}_{||}}$ be decided by a polynomial-time machine $N$ that computes non-adaptive queries $q_1, \dots, q_r$ ($r \le s(|x|)$ for a polynomial $s$) to $\mathrm{SAT}$, receives answer bits $a = (a_1, \dots, a_r) \in \{0, 1\}^r$, and then runs a polynomial-time decision procedure $D(x, a)$. Define two $\mathrm{NP}$ languages:
  - $C_1 = \{(x, 1^k) : \exists S \subseteq \{1, \dots, r\} \text{ with } |S| = k \text{ and } \forall j \in S,\; q_j \in \mathrm{SAT}\}$;
  - $C_2 = \{(x, 1^k) : \exists S \subseteq \{1, \dots, r\} \text{ with } |S| = k,\; (\forall j \in S,\; q_j \in \mathrm{SAT}), \text{ and } D(x, \mathbf{1}_S) = 1\}$.
  Both lie in $\mathrm{NP}$ because $r \le s(|x|)$ is polynomial, so a witness guesses $S$ together with satisfying assignments for every $q_j$ ($j \in S$), and checks $D(x, \mathbf{1}_S) = 1$ in $\mathrm{poly}(|x|)$ time. Let $c^*(x) = |\{j \in \{1, \dots, r\} : q_j \in \mathrm{SAT}\}| \in \{0, \dots, r\}$. Observe that $(x, 1^k) \in C_1 \iff k \le c^*(x)$ (monotone decreasing in $k$). Hence binary search over $\{0, \dots, r\}$ finds $c^*(x)$ using $\lceil \log_2(r + 1) \rceil = O(\log |x|)$ adaptive queries to $C_1$. Then a single query $(x, 1^{c^*(x)}) \in C_2$ determines $D(x, a^*)$: if $S \subseteq \{1, \dots, r\}$ has $|S| = c^*(x)$ and $q_j \in \mathrm{SAT}$ for all $j \in S$, then necessarily $S = \{j : q_j \in \mathrm{SAT}\}$ and $\mathbf{1}_S = a^*$. Reducing $C_1 \sqcup C_2$ to $\mathrm{SAT}$ gives a $\mathrm{P}^{\mathrm{NP}[O(\log n)]}$ algorithm for $L$. $\square$

---

## Proof of Theorem 1 (and Generalized Theorem 2)

We prove the stronger statement for polynomial-time *non-adaptive* (parallel) Turing reductions to $\mathrm{F\text{-}SRW}$; Theorem 1 follows immediately as the special case $t = 1$ (since an $(f, g)$ search-problem reduction from a total single-valued function $F \in \mathrm{FP}^{\mathrm{NP}}$ to $\mathrm{F\text{-}SRW}$ makes exactly one query $\mathcal{A}_1 = f(x)$, which is guaranteed synchronizing, and postprocesses the returned shortest reset word via $G(x, y_1) = g(x, y_1)$).

**Theorem 2.** *Suppose every total single-valued function $F \in \mathrm{FP}^{\mathrm{NP}}$ is computable in $\mathrm{FP}^{\mathrm{F\text{-}SRW}_{||}}$ — i.e., by a deterministic polynomial-time machine that, on input $x$, computes a list of $t \le r(|x|)$ DFA instances $\mathcal{A}_1, \dots, \mathcal{A}_t$ (with $r$ a polynomial), obtains in parallel a vector $y = (y_1, \dots, y_t)$ where $y_j$ is any shortest reset word of $\mathcal{A}_j$ if $\mathcal{A}_j$ is synchronizing and $y_j = \bot$ otherwise, and outputs $G(x, y) = F(x)$ for a polynomial-time function $G$. Then:*
1. $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]} = \mathrm{P}^{\mathrm{NP}_{||}}$ *(i.e., $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$)*;
2. $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$;
3. $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ *(and hence $\mathrm{FNP} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$)*.

**Proof.**
Let $F \colon \Sigma^* \to \Sigma^*$ be any total single-valued function in $\mathrm{FP}^{\mathrm{NP}}$. Since $F$ is computable in polynomial time (with an $\mathrm{NP}$ oracle), there is a polynomial $q$ such that $|F(x)| \le q(|x|)$ for all $x \in \Sigma^*$. By assumption, there are polynomials $r, p$ and deterministic polynomial-time algorithms computing the query tuple $(\mathcal{A}_1, \dots, \mathcal{A}_t)$ (with $t \le r(|x|)$ and $|\mathcal{A}_j| \le p(|x|)$ for all $j$) and the postprocessor $G(x, y)$ such that for *every* valid answer vector $y = (y_1, \dots, y_t)$ we have $G(x, y) = F(x)$.

On input $x$, first compute $(\mathcal{A}_1, \dots, \mathcal{A}_t)$ in polynomial time. Using Lemma 1(1), decide in deterministic polynomial time (with *zero* oracle queries) which instances are valid synchronizing DFAs (with $|Q_j| \ge 1$): let
$$J(x) = \{j \in \{1, \dots, t\} : \mathcal{A}_j \text{ is a valid synchronizing DFA}\}.$$
For $j \notin J(x)$, set $y_j = \bot$. For $j \in J(x)$, write $\mathcal{A}_j = (Q_j, \Gamma_j, \delta_j)$ and $n_j = |Q_j| \ge 1$. By Lemma 1(2),
$$0 \le \ell^*(\mathcal{A}_j) \le M(n_j) = \frac{n_j(n_j - 1)^2}{2} \le p(|x|)^3.$$
Define the polynomial upper bound
$$M_{\mathrm{tot}}(x) := \sum_{j \in J(x)} M(n_j) \le r(|x|) \cdot p(|x|)^3$$
(taking $M_{\mathrm{tot}}(x) = 0$ if $J(x) = \emptyset$), and define the optimal total length
$$S^*(x) := \sum_{j \in J(x)} \ell^*(\mathcal{A}_j) \in \{0, 1, \dots, M_{\mathrm{tot}}(x)\}.$$

**Key rigidity observation.** For any tuple $w = (w_j)_{j \in J(x)}$ such that each $w_j \in \Gamma_j^*$ is a reset word for $\mathcal{A}_j$, we have $|w_j| \ge \ell^*(\mathcal{A}_j)$ for every $j \in J(x)$, so
$$\sum_{j \in J(x)} |w_j| \ge S^*(x),$$
with **equality if and only if $|w_j| = \ell^*(\mathcal{A}_j)$ for every $j \in J(x)$**. Consequently, defining $y(w) = (y_1, \dots, y_t)$ by $y_j = w_j$ for $j \in J(x)$ and $y_j = \bot$ for $j \notin J(x)$:
- There exists at least one resetting tuple $w^*$ with $\sum_{j \in J(x)} |w_j^*| \le S^*(x)$ (take any shortest reset word $w_j^*$ for each $j \in J(x)$);
- For *every* resetting tuple $w$ with $\sum_{j \in J(x)} |w_j| \le S^*(x)$, we have $|w_j| = \ell^*(\mathcal{A}_j)$ for all $j \in J(x)$, so $y(w)$ is a valid answer vector to the $\mathrm{F\text{-}SRW}$ queries, and therefore $G(x, y(w)) = F(x)$.

*(Edge cases: If $J(x) = \emptyset$, the unique empty tuple $w = ()$ satisfies $\sum |w_j| = 0 = S^*(x) = M_{\mathrm{tot}}(x)$ and $y(w) = (\bot, \dots, \bot)$ is the unique valid answer vector, giving $G(x, y(w)) = F(x)$. If $n_j = 1$ for some $j \in J(x)$, then $\ell^*(\mathcal{A}_j) = 0$ and $w_j = \varepsilon$ is the unique shortest reset word of length $0$, even if $\Gamma_j = \emptyset$.)*

Define the language $B_F \subseteq \Sigma^*$ as the disjoint union (using distinct tag prefixes `0`, `1`, `2`):
- $\langle 0, x, 1^s \rangle \in B_F$ iff there exists a tuple $w = (w_j)_{j \in J(x)}$ of reset words $w_j \in \Gamma_j^*$ for $\mathcal{A}_j$ such that $\sum_{j \in J(x)} |w_j| \le s$;
- $\langle 1, x, 1^s, 1^i \rangle \in B_F$ iff there exists such a tuple $w$ with $\sum_{j \in J(x)} |w_j| \le s$ and $|G(x, y(w))| \ge i$;
- $\langle 2, x, 1^s, 1^i, a \rangle \in B_F$ (for $a \in \Sigma$) iff there exists such a tuple $w$ with $\sum_{j \in J(x)} |w_j| \le s$, $|G(x, y(w))| \ge i$, and the $i$-th symbol $G(x, y(w))_i$ equals $a$.

**Membership $B_F \in \mathrm{NP}$.** On an input with unary parameter $1^s$ (and $1^i$ where present), the input length is $N \ge |x| + s$. Compute $(\mathcal{A}_1, \dots, \mathcal{A}_t)$ and $J(x)$ in $\mathrm{poly}(|x|) = \mathrm{poly}(N)$ time. Guess a tuple $w = (w_j)_{j \in J(x)}$ with each $|w_j| \le s$ (each letter of $\Gamma_j$ has encoding length at most $|\mathcal{A}_j| \le p(|x|)$, so the total encoding length of $w$ is at most $\sum_{j \in J(x)} |w_j| \cdot |\mathcal{A}_j| \le s \cdot p(|x|) = \mathrm{poly}(N)$). Verify in $\mathrm{poly}(N)$ time that each $w_j$ is a valid word over $\Gamma_j$, that $\sum_{j \in J(x)} |w_j| \le s$, and that $|\delta_j^*(Q_j, w_j)| = 1$ for all $j \in J(x)$ (by simulating $\delta_j^*(q, w_j)$ for every $q \in Q_j$). For tags `1` and `2`, compute $G(x, y(w))$ in $\mathrm{poly}(|x| + |y(w)|) = \mathrm{poly}(N)$ time and check $|G(x, y(w))| \ge i$ (and $G(x, y(w))_i = a$ for tag `2`). Thus $B_F \in \mathrm{NP}$, and by Cook–Levin every query to $B_F$ reduces in polynomial time to a single query to $\mathrm{SAT}$ (preserving exact query count and non-adaptivity).

Now deduce (1)–(3):

**Proof of (1).** Clearly $\mathrm{P}^{\mathrm{NP}[O(\log n)]} \subseteq \mathrm{P}^{\mathrm{NP}}$, and $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$ by Lemma 2. Conversely, let $L \in \mathrm{P}^{\mathrm{NP}}$, and apply the construction above to its total indicator function $F_L \colon \Sigma^* \to \{0, 1\} \subseteq \Sigma$ (with $F_L(x) = 1$ iff $x \in L$, so $q(|x|) = 1$). Notice that $\langle 0, x, 1^s \rangle \in B_{F_L} \iff s \ge S^*(x)$ (monotone non-decreasing in $s$). Binary search over $\{0, 1, \dots, M_{\mathrm{tot}}(x)\}$ computes $S^*(x)$ using at most
$$\lceil \log_2(M_{\mathrm{tot}}(x) + 1) \rceil \le \lceil \log_2(r(|x|) p(|x|)^3 + 1) \rceil = O(\log |x|)$$
adaptive queries to $B_{F_L}$ (hence to $\mathrm{SAT}$). Finally, make one query $\langle 2, x, 1^{S^*(x)}, 1^1, 1 \rangle \in B_{F_L}$ and return its answer:
- If $x \in L$, then $w^*$ witnesses $\langle 2, x, 1^{S^*(x)}, 1^1, 1 \rangle \in B_{F_L}$ since $G(x, y(w^*)) = F_L(x) = 1$.
- If $x \notin L$, then every resetting tuple $w$ with $\sum |w_j| \le S^*(x)$ yields $G(x, y(w)) = F_L(x) = 0 \neq 1$, so $\langle 2, x, 1^{S^*(x)}, 1^1, 1 \rangle \notin B_{F_L}$.
Thus $L \in \mathrm{P}^{\mathrm{NP}[O(\log n)]}$, proving $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]} = \mathrm{P}^{\mathrm{NP}_{||}}$.

**Proof of (2).** The inclusion $\mathrm{FP}^{\mathrm{NP}_{||}} \subseteq \mathrm{FP}^{\mathrm{NP}}$ is immediate. Conversely, let $F \in \mathrm{FP}^{\mathrm{NP}}$ be a total single-valued function with $|F(x)| \le q(|x|)$. On input $x$, compute $J(x)$, $M_{\mathrm{tot}}(x)$, and $K(x) = q(|x|)$, and ask *in parallel* (one non-adaptive round) the $(M_{\mathrm{tot}}(x) + 1)\bigl(1 + K(x)(1 + |\Sigma|)\bigr) = \mathrm{poly}(|x|)$ queries
$$\langle 0, x, 1^s \rangle,\qquad \langle 1, x, 1^s, 1^i \rangle,\qquad \langle 2, x, 1^s, 1^i, a \rangle$$
to $B_F$ (equivalently, their Cook–Levin reductions to $\mathrm{SAT}$) for all $0 \le s \le M_{\mathrm{tot}}(x)$, $1 \le i \le K(x)$, and $a \in \Sigma$. From the answers:
1. Recover $S^*(x) = \min \{s \in \{0, \dots, M_{\mathrm{tot}}(x)\} : \langle 0, x, 1^s \rangle \in B_F\}$ (well-defined since $\langle 0, x, 1^{M_{\mathrm{tot}}(x)} \rangle \in B_F$).
2. Recover $\ell = \max\bigl(\{0\} \cup \{i \in \{1, \dots, K(x)\} : \langle 1, x, 1^{S^*(x)}, 1^i \rangle \in B_F\}\bigr)$. By the key rigidity observation, every witness $w$ for $s = S^*(x)$ satisfies $G(x, y(w)) = F(x)$, and at least one such witness $w^*$ exists, so $\ell = |F(x)|$.
3. For each $i \in \{1, \dots, \ell\}$, there is a unique $a_i \in \Sigma$ such that $\langle 2, x, 1^{S^*(x)}, 1^i, a_i \rangle \in B_F$, namely $a_i = F(x)_i$. Output $a_1 \cdots a_\ell = F(x)$.

Thus every total single-valued $F \in \mathrm{FP}^{\mathrm{NP}}$ lies in $\mathrm{FP}^{\mathrm{NP}_{||}}$. If $F \in \mathrm{FP}^{\mathrm{NP}}$ is *partial* (may reject on $x \notin \mathrm{dom}(F)$), choose a fresh marker encoding (e.g., prefix `1` to $F(x)$ when $x \in \mathrm{dom}(F)$ and output `0` when $x \notin \mathrm{dom}(F)$) to obtain a total single-valued function $F_{\mathrm{tot}} \in \mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$; then on input $x$, compute $F_{\mathrm{tot}}(x)$ in $\mathrm{FP}^{\mathrm{NP}_{||}}$, accept and strip the leading `1` if it begins with `1`, and reject otherwise. Hence $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$.

**Proof of (3).** Let $R \in \mathrm{NPMV}$ be any multi-valued search problem (in particular any $R \in \mathrm{FNP}$). Since $R \in \mathrm{NPMV}$, there is a polynomial $q$ such that every solution $y$ for $x$ satisfies $|y| \le q(|x|)$, and deciding whether a given prefix $u \in \Sigma^*$ extends to a solution $y$ for $x$ (of some length $\le q(|x|)$) is in $\mathrm{NP}$. Therefore the lexicographically least solution (ordering by length first, then lexicographically) $F_R(x)$ is a partial single-valued function in $\mathrm{FP}^{\mathrm{NP}}$ that refines $R$ (computed by binary-searching or linearly scanning for the shortest valid length $\le q(|x|)$ and then determining each symbol via $\mathrm{NP}$ prefix queries, rejecting if no solution exists). By (2), $F_R \in \mathrm{FP}^{\mathrm{NP}_{||}}$, so $R \in_c \mathrm{FP}^{\mathrm{NP}_{||}}$. $\square$

*(Remark on Theorem 1's specialization.)* In `1004.3246v2`, `appendix.tex` L107–117, an $(f, g)$ reduction from a total single-valued $F \in \mathrm{FP}^{\mathrm{NP}}$ (viewed as $R_F = \{(x, F(x)) : x \in \Sigma^*\}$) to $\mathrm{F\text{-}SRW}$ yields for every $x$ a single synchronizing DFA $\mathcal{A}_1 = f(x)$ (so $t = 1$, $J(x) = \{1\}$) and postprocessor $G(x, y_1) = g(x, y_1) = F(x)$ for every shortest reset word $y_1$ of $\mathcal{A}_1$. Thus Theorem 2 directly implies Theorem 1. The same proof holds verbatim when $\Gamma_j$ is restricted to any fixed alphabet with $|\Gamma| \ge 2$.

*(Remark on adaptive Turing reductions.)* By contrast, under unrestricted *adaptive* polynomial-time Turing reductions, $\mathrm{F\text{-}SRW}$ is trivially $\mathrm{FP}^{\mathrm{NP}}$-complete: membership $\mathrm{F\text{-}SRW} \in \mathrm{FP}^{\mathrm{NP}}$ is proved in `1004.3246v2` (`main.tex` L538–576), and hardness follows immediately because $\mathrm{shortest-reset-word}$ is $\mathrm{DP}$-complete (hence $\mathrm{NP}$-hard; `1004.3246v2`, `main.tex` L166–168) and deciding $(\mathcal{A}, k) \in \mathrm{shortest-reset-word}$ takes one call to $\mathrm{F\text{-}SRW}$ (accept iff the oracle returns a reset word $w$ for $\mathcal{A}$ of length $k$).

*(Remark on related $\mathrm{FP}^{\mathrm{NP}[\log,\mathrm{wit}]}$ prior art and `MAX-SAT`.)* Our rigidity proof fits the broader framework of optimal-witness and parallel-query function classes studied by Krentel [Kre88], Buss–Hay [BH88], Selman [Sel94], Jenner–Torán (1995), and Chen–Toda (1995); we make no claim to inventing the general $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$ / $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$ collapse mechanism itself, which we specialize here to resolve Olschewski and Ummels's exact open question for $\mathrm{F\text{-}SRW}$ (and generalize to `t = poly(n)` non-adaptive calls). In `1004.3246v2` (`main.tex` L534–536), Olschewski and Ummels remarked that the same open gap appeared to occur for finding an optimal assignment to $\mathrm{max-sat}$; indeed, the same argument applies to any search problem in $\mathrm{NPMV}$ whose optimal objective value is bounded by a polynomial in the input size (including $\mathrm{max-sat}$ assignment search, whose optimal number of satisfied clauses lies in $\{0, \dots, m\}$).

---

## Verification

- [verify.py](file:///Users/kolin/Documents/open-math/targets/olschewski-1004.3246-srw-fpnp/verify.py) runs in pure exact integer arithmetic (`AST_BAD: []`, zero floats/division/modulo/powers/complex/unused imports) and verifies:
  1. Lemma 1 (pair-graph synchronizability vs exact subset-BFS, greedy pair-merging reset word validity, and $\ell^*(\mathcal{A}) \le M(n) = n(n-1)^2 / 2$) on edge cases ($n = 1$ with empty/binary alphabet, non-synchronizing DFAs), Černý automata $C_2, \dots, C_7$ (exact $\ell^*(C_n) = (n-1)^2$), and exhaustive/seeded random DFAs ($n = 2..5$).
  2. Lemma 2 (Buss–Hay census reduction $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$) exhaustively on all $2^r$ oracle answer vectors for $r = 1..8$ (and sampled $r = 12$) with exact query count $\le \lceil \log_2(r + 1) \rceil + 1$.
  3. Theorem 2's key rigidity property $S^*(x) = \sum_{j \in J(x)} \ell^*(\mathcal{A}_j)$ and the exact $B_F$ binary-search and 1-round parallel-query reconstructions on multi-solution synchronizing DFAs mixed with non-synchronizing and $1$-state DFAs, plus concrete `ODD-MAX-WEIGHT-SAT` and `MAX-WEIGHT-SAT-VALUE` instances and the `J = ∅` edge case.

---

## References

- **[BH88]** S. R. Buss and L. Hay, *On truth-table reducibility to SAT and the difference hierarchy over NP*, Proc. 3rd Structure in Complexity Theory, pp. 224–233, 1988. `doi:10.1109/sct.1988.5282`.
- **[Kre88]** M. W. Krentel, *The complexity of optimization problems*, J. Comput. Syst. Sci. 36(3):490–509, 1988. `doi:10.1016/0022-0000(88)90039-6`.
- **[OU10]** J. Olschewski and M. Ummels, *The complexity of finding reset words in finite automata*, `arXiv:1004.3246v2` (MFCS 2010, LNCS 6281). `doi:10.1007/978-3-642-15155-2_50`.
- **[Pin83]** J.-É. Pin, *On two combinatorial problems arising from automata theory*, Ann. Discrete Math. 17:535–548, 1983. `doi:10.1016/s0304-0208(08)73432-7`.
- **[Sel94]** A. L. Selman, *A taxonomy of complexity classes of functions*, J. Comput. Syst. Sci. 48(2):357–381, 1994. `doi:10.1016/s0022-0000(05)80009-1`.
