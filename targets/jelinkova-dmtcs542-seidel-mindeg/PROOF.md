# $\mathrm{NP}$-Completeness of Seidel Switching to Minimum Degree $\ge \lceil n/2 \rceil + k$ for Every Fixed $k \ge 0$

## 1. Problem Statement and Main Theorem

Source: Eva Jelínková, Ondřej Suchý, Petr Hliněný, and Jan Kratochvíl, *Parameterized Problems Related to Seidel's Switching*, *Discrete Mathematics & Theoretical Computer Science* **13:2** (2011), 19–42 (`doi:10.46298/dmtcs.542`, `hal:hal-00990491` v1; canonical VoR PDF `407,618` bytes, `24` pp. matching printed `pp. 19–42`, SHA-256 `6de9de36dcdf42857b054b6420c40f12abaa25191aab8191ab47e5df9a77ba6a`), §7 Open Problems (p. 40):

> **Parameterization above guaranteed value** It is not known whether it is possible to decide in polynomial time whether the input graph is switching-equivalent to a graph having all degrees at least $\lceil n/2 \rceil + k$, where $k$ is a fixed constant.

For a simple undirected graph $G = (V, E)$ on $n = |V|$ vertices and $A \subseteq V$, Seidel's switch $S(G, A)$ has vertex set $V$ and edge set $E \triangle \{xy : x \in A,\; y \in V \setminus A\}$ (Def. 2.2, p. 21). Two graphs $G, H$ are switching-equivalent iff $S(G, A) \cong H$ for some $A \subseteq V$. Because minimum degree is isomorphism-invariant, $G$ is switching-equivalent to a graph with all degrees at least $d$ iff there exists $A \subseteq V$ such that $d_{S(G,A)}(u) \ge d$ for every $u \in V$.

Define $\mathrm{Switch-Above-Half}_k$ as the decision problem asking, on input a simple undirected graph $G$ on $n$ vertices, whether there exists $A \subseteq V(G)$ such that $\delta(S(G, A)) \ge \lceil n/2 \rceil + k$.

**Theorem 1.** *Let $k \in \mathbb{Z}$ be any fixed integer constant.*
1. *If $k \le -1$, then every simple graph $G$ is a YES-instance of $\mathrm{Switch-Above-Half}_k$ (so the problem is in $\mathrm{P}$).*
2. *If $k \ge 0$, then $\mathrm{Switch-Above-Half}_k$ is $\mathrm{NP}$-complete (and remains $\mathrm{NP}$-complete when restricted to graphs of odd order $n$).*

*(Remark: For $k = 0$ restricted to graphs of **even** order $n = 2r$, every graph is a YES-instance by the same edge-maximization argument as part (1).)*

---

## 2. Preliminaries

### Proof of Theorem 1(1) (and even-$n$, $k = 0$ remark)

Let $G$ be any simple graph on $n \ge 1$ vertices, and choose $A \subseteq V(G)$ maximizing $|E(S(G, A))|$. For every vertex $u \in V(G)$, switching $u$ alone changes the number of edges by $(n - 1) - 2 d_{S(G,A)}(u)$. By maximality, $(n - 1) - 2 d_{S(G,A)}(u) \le 0$, so $d_{S(G,A)}(u) \ge (n - 1)/2$.
- If $n = 2r + 1$ is odd, then $d_{S(G,A)}(u) \ge r = \lceil n/2 \rceil - 1 \ge \lceil n/2 \rceil + k$ for every $k \le -1$.
- If $n = 2r$ is even, then $d_{S(G,A)}(u) \ge r - 1/2$, and since degrees are integers, $d_{S(G,A)}(u) \ge r = \lceil n/2 \rceil \ge \lceil n/2 \rceil + k$ for every $k \le 0$.

(A graph satisfying these bounds is also found in $O(n^3)$ time by repeatedly switching any vertex of degree strictly less than $(n - 1)/2$, as each switch strictly increases $|E| \le \binom{n}{2}$.) $\square$

### Seidel Matrix and Twin-Lock Lemma

For any simple graph $G = (V, E)$ on $n$ vertices, define its symmetric *Seidel matrix* $B \in \{0, +1, -1\}^{V \times V}$ by $B_{uu} = 0$, $B_{uv} = +1$ if $uv \in E$, and $B_{uv} = -1$ if $u \neq v$ and $uv \notin E$. Conversely, every symmetric matrix $B \in \{0, +1, -1\}^{V \times V}$ with zero diagonal uniquely defines a simple graph $G$ on $V$.

Subsets $A \subseteq V$ biject with sign vectors $x \in \{+1, -1\}^V$ via $x_u = -1$ if $u \in A$ and $x_u = +1$ if $u \notin A$. For distinct $u, v \in V$, we have $uv \in E(S(G, A)) \iff x_u x_v B_{uv} = +1$, and $uv \notin E(S(G, A)) \iff x_u x_v B_{uv} = -1$. Define the *score* of vertex $u$ under $x$ by
$$\sigma_x(u) := x_u (Bx)_u = \sum_{v \in V \setminus \{u\}} x_u x_v B_{uv} = 2 d_{S(G,A)}(u) - (n - 1).$$
Note that $\sigma_{-x}(u) = \sigma_x(u)$ for every $u \in V$ (reflecting $S(G, V \setminus A) = S(G, A)$). When $n$ is odd, $\lceil n/2 \rceil = (n + 1)/2$, so for any fixed integer $k \ge 0$, setting $t := 2k + 2 \ge 2$ (an even integer), we have
$$d_{S(G,A)}(u) \ge \lceil n/2 \rceil + k \iff 2 d_{S(G,A)}(u) - (n - 1) \ge 2k + 2 = t \iff \sigma_x(u) \ge t.$$

**Lemma 1 (Twin-Lock).** *Let $t \ge 2$, let $x \in \{+1, -1\}^V$ satisfy $\sigma_x(w) \ge t$ for all $w \in V$, and let $u, v \in V$ be distinct.*
1. *If $u, v$ are exact true twins ($B_{uv} = +1$ and $B_{uw} = B_{vw}$ for all $w \in V \setminus \{u, v\}$), then $x_u = x_v$.*
2. *If $u, v$ are exact anti-twins ($B_{uv} = -1$ and $B_{uw} = -B_{vw}$ for all $w \in V \setminus \{u, v\}$), then $x_u = -x_v$.*

*Proof.*
1. If $x_u = -x_v$, then $x_u x_v B_{uv} = -1$, $x_v x_u B_{vu} = -1$, and for every $w \in V \setminus \{u, v\}$ we have $x_u x_w B_{uw} + x_v x_w B_{vw} = (x_u + x_v) x_w B_{uw} = 0$. Hence $\sigma_x(u) + \sigma_x(v) = -2$, contradicting $\sigma_x(u) + \sigma_x(v) \ge 2t \ge 4$.
2. If $x_u = x_v$, then $x_u x_v B_{uv} = -1$, $x_v x_u B_{vu} = -1$, and for every $w \in V \setminus \{u, v\}$ we have $x_u x_w B_{uw} + x_v x_w B_{vw} = x_u x_w (B_{uw} - B_{uw}) = 0$. Hence $\sigma_x(u) + \sigma_x(v) = -2 < 2t$, a contradiction. $\square$

### Reduction from $3\mathrm{SAT}$ to Balanced Monotone $3\mathrm{SAT}$

Call a CNF formula $\Phi$ on variables $\{1, \dots, 2N\}$ a *padded Monotone $3$-CNF* if:
- $\Phi$ has $M = M_+ + M_- \ge 1$ clauses, partitioned into $M_+$ all-positive clauses $C_+$ and $M_-$ all-negative clauses $C_-$;
- every clause contains exactly $3$ distinct variables;
- $\Phi$ is equisatisfiable with the condition that $\Phi$ admits a *balanced* satisfying assignment $\alpha \in \{+1, -1\}^{2N}$ (interpreting $+1$ as true, $-1$ as false) with $\sum_{i=1}^{2N} \alpha_i = 0$.

**Lemma 2.** *There is a deterministic polynomial-time reduction mapping any $3$-CNF formula $\psi$ to a padded Monotone $3$-CNF $\Phi$ on $2N$ variables ($N \ge 3$) with $M \ge 1$ clauses such that $\psi$ is satisfiable if and only if $\Phi$ admits a balanced satisfying assignment $\alpha \in \{+1, -1\}^{2N}$ with $\sum_{i=1}^{2N} \alpha_i = 0$.*

*Proof.* First simplify $\psi$: if $\psi$ contains an empty clause, replace $\psi$ by the fixed unsatisfiable monotone $3$-CNF on $5$ variables consisting of all $\binom{5}{3} = 10$ all-positive $3$-clauses and all $10$ all-negative $3$-clauses (by the pigeonhole principle, every assignment makes at least $3$ variables true or at least $3$ variables false). Otherwise delete tautological clauses (containing both $y$ and $\neg y$), deduplicate literals within each clause, and repeatedly perform unit propagation on any $1$-literal clause (stopping with the fixed unsatisfiable $20$-clause formula upon contradiction, or with the single satisfiable clause $(v_1 \lor v_2 \lor v_3)$ if no clauses remain).

Every remaining clause now has $2$ or $3$ distinct variables and no complementary pair. For each variable $y_i$ appearing negated, introduce a fresh variable $\bar{y}_i$, replace every occurrence of $\neg y_i$ by $\bar{y}_i$, and add the two binary clauses $(y_i \lor \bar{y}_i)$ and $(\neg y_i \lor \neg \bar{y}_i)$ (which together force $\bar{y}_i = \neg y_i$). Every clause is now purely all-positive (of length $2$ or $3$) or purely all-negative (of length $2$), with distinct variables.

Finally, eliminate every length-$2$ clause $c$ using three fresh distinct variables $a_c, b_c, d_c$:
- replace $(p \lor q)$ by $(p \lor q \lor a_c),\; (p \lor q \lor b_c),\; (p \lor q \lor d_c),\; (\neg a_c \lor \neg b_c \lor \neg d_c)$ (if $p = q = 0$, the first three force $a_c = b_c = d_c = 1$, falsifying the fourth; if $p \lor q = 1$, setting $a_c = b_c = d_c = 0$ satisfies all four);
- replace $(\neg p \lor \neg q)$ by $(\neg p \lor \neg q \lor \neg a_c),\; (\neg p \lor \neg q \lor \neg b_c),\; (\neg p \lor \neg q \lor \neg d_c),\; (a_c \lor b_c \lor d_c)$ (if $p = q = 1$, the first three force $a_c = b_c = d_c = 0$, falsifying the fourth; if $\neg p \lor \neg q = 1$, setting $a_c = b_c = d_c = 1$ satisfies all four).

Let $\Phi$ be the resulting monotone $3$-CNF on $N_0 \ge 3$ variables with $M \ge 1$ clauses (every clause has $3$ distinct variables). Set $N := N_0$ and append $N$ unused dummy variables (giving $2N$ variables in total). Clearly any balanced satisfying assignment of $\Phi$ satisfies $\Phi$. Conversely, if $\Phi$ has a satisfying assignment on the $N$ active variables with $p$ true and $N - p$ false variables ($0 \le p \le N$), setting $N - p$ dummy variables to true and $p$ dummy variables to false yields a balanced satisfying assignment with $N$ true and $N$ false variables. All steps run in linear time in $|\psi|$. $\square$

---

## 3. Proof of Theorem 1(2)

Fix any integer $k \ge 0$ and set $t := 2k + 2 \ge 2$ (even).

**Membership in $\mathrm{NP}$.** Given $G = (V, E)$, a nondeterministic verifier guesses $A \subseteq V$, computes the degrees of $S(G, A)$ in $O(|V|^2)$ time, and accepts iff every vertex has degree at least $\lceil |V|/2 \rceil + k$.

**Construction.** Given a $3$-CNF formula $\psi$, apply Lemma 2 in polynomial time to obtain a padded Monotone $3$-CNF $\Phi$ on $2N$ variables ($N \ge 3$) with $M = M_+ + M_- \ge 1$ clauses $C = C_+ \sqcup C_-$. Identify each clause $c_j \in C$ with its $3$-element subset of $\{1, \dots, 2N\}$.

Define the positive integer parameters:
$$m := M + 1, \qquad K := M + 3, \qquad s := 2mK + M + t + 4,$$
$$U_{\mathrm{sz}} := 2Ns + M + 2mK, \qquad K_Q := U_{\mathrm{sz}} + t + 2,$$
$$R := \begin{cases} R_0 & \text{if } R_0 \equiv M - 1 + K_Q \pmod{2}, \\ R_0 + 1 & \text{otherwise}, \end{cases} \quad \text{where } R_0 := K_Q + 6s + 2mK + M + 2,$$
$$L := R + K_Q + U_{\mathrm{sz}} + t + 10, \qquad Q_{\mathrm{sz}} := 2L - K_Q.$$

Observe the exact parity and size properties:
- Since $2Ns, 2mK, t$ are all even, $K_Q \equiv M \pmod{2}$.
- Hence $R \equiv M - 1 + K_Q \equiv 2M - 1 \equiv 1 \pmod{2}$ ($R$ is always **odd**), and $R - K_Q \equiv M - 1 \pmod{2}$.
- Since $L > K_Q$, we have $Q_{\mathrm{sz}} > L > 0$.
- The total number of vertices is
  $$n := 2L + Q_{\mathrm{sz}} + R + U_{\mathrm{sz}} = 4L + R + (U_{\mathrm{sz}} - K_Q) = 4L + R - t - 2,$$
  which is always **odd** (since $4L$ and $t + 2$ are even and $R$ is odd). Moreover, $m, K, s, U_{\mathrm{sz}}, K_Q, R, L, Q_{\mathrm{sz}}, n = O(N M^2 + k)$, which is polynomial in $|\psi|$ for every fixed $k \ge 0$.

Partition the vertex set $V$ of size $n$ into disjoint sets
$$V = P^+ \sqcup P^- \sqcup Q \sqcup A \sqcup U, \qquad U = \Bigl(\bigsqcup_{i=1}^{2N} V_i\Bigr) \sqcup C \sqcup \Bigl(\bigsqcup_{r=0}^{K-1} Z_+^{(r)}\Bigr) \sqcup \Bigl(\bigsqcup_{r=0}^{K-1} Z_-^{(r)}\Bigr),$$
with $|P^+| = |P^-| = L$, $|Q| = Q_{\mathrm{sz}}$, $|A| = R$, $|V_i| = s$, $|C| = M$, $|Z_+^{(r)}| = |Z_-^{(r)}| = m$ (write $Z_+ := \bigsqcup_{r=0}^{K-1} Z_+^{(r)}$ and $Z_- := \bigsqcup_{r=0}^{K-1} Z_-^{(r)}$, so $|Z_+| = |Z_-| = mK$ and $|U| = U_{\mathrm{sz}}$). Order the vertices of $A$ arbitrarily as $a_1, \dots, a_R$.

First define the symmetric $\pm 1$ entries of $B$ within $U$ (with $B_{uu} = 0$):
- $B(V_i, V_i) = +1$ (between distinct vertices of $V_i$), and $B(V_i, V_{i'}) = -1$ for $i \neq i'$.
- $B(C, C) = -1$ (between distinct clauses).
- For $u \in V_i$ and $c_j \in C$:
  $$B(u, c_j) = \begin{cases} +1 & \text{if } c_j \in C_+ \text{ and } i \in c_j, \\ -1 & \text{if } c_j \in C_+ \text{ and } i \notin c_j, \\ -1 & \text{if } c_j \in C_- \text{ and } i \in c_j, \\ +1 & \text{if } c_j \in C_- \text{ and } i \notin c_j. \end{cases}$$
- $B(Z_+, Z_+) = -1$, $B(Z_-, Z_-) = -1$ (between distinct vertices), and $B(Z_+, Z_-) = +1$.
- $B(Z_+ \cup Z_-, V_i) = +1$ for all $i \in \{1, \dots, 2N\}$, and $B(Z_+ \cup Z_-, C) = -1$.

Next assign each vertex $u \in U$ an integer target bias $b_u$:
- For $u \in V_i$, let $d_i := \sum_{j=1}^M B(u, c_j) \in [-M, M]$ (identical for all $u \in V_i$), and pick the unique $b_u \in \{-d_i, -d_i + 1\}$ satisfying $b_u - K_Q \equiv R \pmod{2}$. Note $b_u + d_i \in \{0, 1\}$ and $|b_u| \le M + 1$.
- For $c_j \in C$, set $b_{c_j} := 6s + M - 1$. (Since $R - K_Q \equiv M - 1 \pmod{2}$, we have $b_{c_j} - K_Q \equiv R \pmod{2}$.)
- For $z \in Z_+^{(r)}$ ($0 \le r \le K - 1$), set $b_z := -2s + M - 2mK + 2r + 1$. (Since $R - K_Q \equiv M - 1 \equiv M + 1 \pmod{2}$, we have $b_z - K_Q \equiv R \pmod{2}$.)
- For $z \in Z_-^{(r)}$ ($0 \le r \le K - 1$), set $b_z := 2s + M + 2r + 1$. (Again $b_z - K_Q \equiv R \pmod{2}$.)

For every $u \in U$, set $b_u' := b_u - K_Q$ and $m_u := (R + b_u')/2$. By the congruence checks above, $R + b_u'$ is always even, so $m_u \in \mathbb{Z}$. Moreover, for every $u \in U$, $|b_u| \le \max(M + 1,\; 6s + M - 1,\; 2s + M + 2mK + 1) \le 6s + 2mK + M + 1$ (since $s = 2mK + M + t + 4 \ge 1$), so
$$|b_u'| \le K_Q + |b_u| \le K_Q + 6s + 2mK + M + 1 = R_0 - 1 < R,$$
giving $0 < m_u < R$.

Now complete the symmetric matrix $B$ on all of $V$ (with $B_{vv} = 0$):
- $B(P^+, P^+) = B(P^-, P^-) = +1$, $B(P^+, P^-) = -1$.
- $B(P^+, Q \cup A \cup U) = +1$, $B(P^-, Q \cup A \cup U) = -1$.
- $B(Q, Q) = -1$, $B(A, A) = -1$, $B(Q, A) = +1$, $B(Q, U) = -1$.
- For each $u \in U$ and $a_\ell \in A$ ($1 \le \ell \le R$): $B(u, a_\ell) = +1$ if $\ell \le m_u$, and $B(u, a_\ell) = -1$ if $\ell > m_u$.

Let $G = G(k, \Phi)$ be the simple graph of order $n$ determined by $B$. Obviously $G$ is constructed in polynomial time.

---

### Claim ($\Rightarrow$): If $\exists A^* \subseteq V$ with $\delta(S(G, A^*)) \ge \lceil n/2 \rceil + k$, then $\Phi$ has a balanced satisfying assignment.

Let $x \in \{+1, -1\}^V$ be the sign vector corresponding to $A^*$, so $\sigma_x(v) \ge t$ for every $v \in V$.

**Step 1 (Twin-Lock on $P^+, P^-$, and $V_i$).**
Every pair of distinct vertices in $P^+$ (resp. $P^-$, resp. $V_i$) are exact true twins: in particular, all $s$ vertices in $V_i$ share the same $d_i$, hence the same $b_u$ and $m_u$, and therefore the same adjacencies to $A$ as well as to all other blocks. Moreover, every $(p^+, p^-) \in P^+ \times P^-$ is an exact anti-twin pair across all of $V$. By Lemma 1 and the global flip symmetry $x \mapsto -x$, we may assume without loss of generality that
$$x|_{P^+} = +1, \qquad x|_{P^-} = -1,$$
and that each $V_i$ is monochromatic, writing $x|_{V_i} \equiv x_i \in \{+1, -1\}$ for $i \in \{1, \dots, 2N\}$. Note that for every $w \in Q \cup A \cup U$, the total contribution of $P^+ \cup P^-$ to $(Bx)_w$ is $L \cdot (+1)(+1) + L \cdot (-1)(-1) = +2L$.

**Step 2 (Simultaneous Lock on $Q$ and $A$).**
Let $f_Q := |\{q \in Q : x_q = -1\}|$ and $f_A := |\{a \in A : x_a = -1\}|$. Thus $\sum_{q \in Q} x_q = Q_{\mathrm{sz}} - 2f_Q$ and $\sum_{a \in A} x_a = R - 2f_A$.
- If $f_Q \ge f_A$ and $f_Q \ge 1$, pick any $q \in Q$ with $x_q = -1$. Then
  $$\begin{aligned}
  \sigma_x(q) &= (-1)(2L) + \sum_{q' \in Q \setminus \{q\}} (-1) x_{q'} (-1) + \sum_{a \in A} (-1) x_a (+1) + \sum_{u \in U} (-1) x_u (-1) \\
  &\le -2L + \bigl((Q_{\mathrm{sz}} - 2f_Q) + 1\bigr) - (R - 2f_A) + U_{\mathrm{sz}} \\
  &= -K_Q - R + U_{\mathrm{sz}} + 1 + 2(f_A - f_Q) = -t - R - 1 + 2(f_A - f_Q) \le -t - R - 1 < t,
  \end{aligned}$$
  a contradiction (using $Q_{\mathrm{sz}} - 2L = -K_Q$ and $K_Q = U_{\mathrm{sz}} + t + 2$).
- If $f_A > f_Q$ (so $f_A \ge 1$ and $f_Q - f_A \le -1$), pick any $a \in A$ with $x_a = -1$. Then
  $$\begin{aligned}
  \sigma_x(a) &= (-1)(2L) + \sum_{q \in Q} (-1) x_q (+1) + \sum_{a' \in A \setminus \{a\}} (-1) x_{a'} (-1) + \sum_{u \in U} (-1) x_u B(a, u) \\
  &\le -2L - (Q_{\mathrm{sz}} - 2f_Q) + \bigl((R - 2f_A) + 1\bigr) + U_{\mathrm{sz}} \\
  &= -4L + K_Q + R + U_{\mathrm{sz}} + 1 + 2(f_Q - f_A) = -3L - t - 9 + 2(f_Q - f_A) \le -3L - t - 11 < t,
  \end{aligned}$$
  a contradiction (using $L = R + K_Q + U_{\mathrm{sz}} + t + 10$).

Therefore $f_Q = f_A = 0$, i.e., $x|_{Q \cup A} = +1$.

Consequently, for every $u \in U$, the total contribution of $P^+ \cup P^- \cup Q \cup A$ to $(Bx)_u$ is exactly
$$2L - Q_{\mathrm{sz}} + \bigl(m_u - (R - m_u)\bigr) = K_Q + (2m_u - R) = K_Q + b_u' = b_u,$$
so $\sigma_x(u) = x_u \bigl(b_u + \sum_{v \in U \setminus \{u\}} x_v B_{uv}\bigr)$.

**Step 3 (Exact Balance $\Sigma := \sum_{i=1}^{2N} x_i = 0$).**
Note that $\Sigma$ is an even integer. Define
$$f := |\{c_j \in C : x_{c_j} = -1\}| \in \{0, \dots, M\}, \qquad p_+ := |\{z \in Z_+ : x_z = +1\}| \in \{0, \dots, mK\}, \qquad p_- := |\{z \in Z_- : x_z = -1\}| \in \{0, \dots, mK\}.$$
Thus $\sum_{c \in C} x_c = M - 2f$, $\sum_{z \in Z_+} x_z = -mK + 2p_+$, and $\sum_{z \in Z_-} x_z = mK - 2p_-$.

- **Case $|\Sigma| \ge 4$:** Choose $i \in \{1, \dots, 2N\}$ with $x_i = \mathrm{sgn}(\Sigma)$, so $x_i \Sigma = |\Sigma| \ge 4$, and pick any $u \in V_i$. Its score is
  $$\begin{aligned}
  \sigma_x(u) &= x_i b_u + (s - 1) - s x_i (\Sigma - x_i) + x_i \sum_{c_j \in C} x_{c_j} B(u, c_j) + x_i \sum_{z \in Z_+ \cup Z_-} x_z \\
  &= (2s - 1) - s x_i \Sigma + x_i (b_u + d_i) - 2 x_i \sum_{c_j : x_{c_j} = -1} B(u, c_j) + x_i \sum_{z \in Z_+ \cup Z_-} x_z \\
  &\le (2s - 1) - 4s + 1 + 2M + 2mK = -2s + 2M + 2mK = -2mK - 2t - 8 < t,
  \end{aligned}$$
  using $b_u + d_i \in \{0, 1\}$, $|Z_+ \cup Z_-| = 2mK$, and $s = 2mK + M + t + 4$. Contradiction!

- **Case $\Sigma = +2$:** For any $z \in Z_+^{(r)}$ (resp. $z \in Z_-^{(r)}$) with $0 \le r \le K - 1$, write $\sigma_x(z) = x_z h_r^+(z) + 1$ (resp. $\sigma_x(z) = x_z h_r^-(z) + 1$), where since $B(Z_\pm, Z_\pm) = -1$ (so $-\sum_{z' \in Z_\pm \setminus \{z\}} x_{z'} = -\sum_{z' \in Z_\pm} x_{z'} + x_z$, giving $+x_z^2 = +1$ upon multiplying by $x_z$):
  $$\begin{aligned}
  h_r^+ &= b_z + s\Sigma - (M - 2f) + (mK - 2p_+) + (mK - 2p_-) = 2(f + r - p_+ - p_-) + 1, \\
  h_r^- &= b_z + s\Sigma - (M - 2f) + (-mK + 2p_-) + (-mK + 2p_+) = 4s + 2f + 2r + 1 - 2mK + 2(p_+ + p_-).
  \end{aligned}$$
  Since $s = 2mK + M + t + 4$ and $p_+, p_- \ge 0$, we have $h_r^- \ge 4s - 2mK + 1 = 6mK + 4M + 4t + 17 > t + 1$. Thus if any $z \in Z_-^{(r)}$ had $x_z = -1$, we would get $\sigma_x(z) = -h_r^- + 1 < -t < t$, a contradiction! Hence $p_- = 0$ (all of $Z_-$ has sign $+1$).

  Setting $p_- = 0$ in $h_r^+$ gives
  $$h_r^+ = 2(f + r - p_+) + 1, \qquad \sigma_x(z) = x_z h_r^+ + 1 \quad \text{for every } z \in Z_+^{(r)}.$$
  Notice that $h_r^+$ is an **odd** integer for every $r \in \{0, \dots, K - 1\}$:
  - if $h_r^+ \ge 1$ and $x_z = -1$, then $\sigma_x(z) = -h_r^+ + 1 \le 0 < t$;
  - if $h_r^+ \le -1$ and $x_z = +1$, then $\sigma_x(z) = h_r^+ + 1 \le 0 < t$.
  Hence for every $r \in \{0, \dots, K - 1\}$ and every $z \in Z_+^{(r)}$,
  $$x_z = +1 \iff h_r^+ \ge 1 \iff r \ge p_+ - f.$$
  Put $c := p_+ - f \in \mathbb{Z}$.
  - If $c \le 0$, then every $z \in Z_+$ has $x_z = +1$, so $p_+ = mK$, forcing $c = mK - f \ge (M + 1)(M + 3) - M = M^2 + 3M + 3 > 0$, contradiction.
  - If $c \ge K$, then every $z \in Z_+$ has $x_z = -1$, so $p_+ = 0$, forcing $c = -f \le 0 < K$, contradiction.
  Therefore $1 \le c \le K - 1$. The vertices of $Z_+$ with sign $+1$ are precisely $\bigsqcup_{r=c}^{K-1} Z_+^{(r)}$, so
  $$p_+ = m(K - c) = m(K - p_+ + f) \implies (m + 1) p_+ = m(K + f).$$
  Since $\gcd(m, m + 1) = 1$, this forces $(m + 1) \mid (K + f)$. However, $m + 1 = M + 2$, $K = M + 3$, and $0 \le f \le M$, so
  $$M + 2 < M + 3 \le K + f \le 2M + 3 < 2(M + 2),$$
  impossible!

- **Case $\Sigma = -2$:** Symmetrically, let $q_- := mK - p_- = |\{z \in Z_- : x_z = +1\}| \in \{0, \dots, mK\}$. For $z \in Z_+^{(r)}$,
  $$h_r^+ = b_z - 2s - (M - 2f) + (mK - 2p_+) + (mK - 2p_-) = -4s + 2f + 2r + 1 - 2(p_+ + p_-) \le -4s + 2M + 2K - 1.$$
  Since $s = 2mK + M + t + 4$ and $m \ge 2$, we have $4s - 2M - 2K + 1 > t + 1$. Thus any $z \in Z_+^{(r)}$ with $x_z = +1$ gives $\sigma_x(z) = h_r^+ + 1 < -t < t$, contradiction. Hence $p_+ = 0$ (all of $Z_+$ has sign $-1$).

  Setting $p_+ = 0$ for $z \in Z_-^{(r)}$ (where $\sum_{z' \in Z_-} x_{z'} = 2q_- - mK$ and $\sum_{z' \in Z_+} x_{z'} = -mK$) gives
  $$h_r^- = (2s + M + 2r + 1) - 2s - (M - 2f) + (mK - 2q_-) - mK = 2(f + r - q_-) + 1,$$
  with $\sigma_x(z) = x_z h_r^- + 1$. This is identical to the $\Sigma = +2$ equation with $q_-$ in place of $p_+$, yielding $(m + 1) q_- = m(K + f)$ and the exact same contradiction $(M + 2) \mid (K + f)$.

Since $\Sigma$ is even, we conclude that $\Sigma = 0$.

**Step 4 (Locking $Z_+$, $Z_-$, and $C$).**
With $\Sigma = 0$:
- For any $z \in Z_+^{(r)}$ with $x_z = +1$, we have $h_r^+ = -2s + 2f + 2r + 1 - 2(p_+ + p_-) \le -2s + 2M + 2K - 1 < -t - 1$ (since $2s = 4mK + 2M + 2t + 8$ and $4mK \ge 8K > 2K$), so $\sigma_x(z) = h_r^+ + 1 < -t < t$, contradiction. Thus $p_+ = 0$ ($x|_{Z_+} = -1$).
- For any $z \in Z_-^{(r)}$ with $x_z = -1$, we have $h_r^- = 2s + 2f + 2r + 1 + 2(p_+ + p_-) - 2mK \ge 2s - 2mK + 1 = 2mK + 2M + 2t + 9 > t + 1$, so $\sigma_x(z) = -h_r^- + 1 < -t < t$, contradiction. Thus $p_- = 0$ ($x|_{Z_-} = +1$).

Therefore $\sum_{z \in Z_+ \cup Z_-} x_z = -mK + mK = 0$. Now suppose for contradiction that $f \ge 1$, and pick any $c_j \in C$ with $x_{c_j} = -1$. Compute the contribution of $V_1, \dots, V_{2N}$ to $(Bx)_{c_j}$:
- If $c_j \in C_+$: $\sum_{i=1}^{2N} s x_i B(V_i, c_j) = s\bigl(2\sum_{i \in c_j} x_i - \Sigma\bigr) = 2s \sum_{i \in c_j} x_i \ge -6s$.
- If $c_j \in C_-$: $\sum_{i=1}^{2N} s x_i B(V_i, c_j) = s\bigl(\Sigma - 2\sum_{i \in c_j} x_i\bigr) = -2s \sum_{i \in c_j} x_i \ge -6s$.

Hence
$$\sigma_x(c_j) = -b_{c_j} + \sum_{j' \neq j} (-1) x_{c_{j'}} (-1) - \sum_{i=1}^{2N} s x_i B(V_i, c_j) + 0 \le -(6s + M - 1) + (M + 1 - 2f) + 6s = 2 - 2f \le 0 < t,$$
a contradiction! Thus $f = 0$, i.e., $x|_C = +1$.

**Step 5 (Satisfaction of $\Phi$).**
Consider the balanced assignment $\alpha = (x_1, \dots, x_{2N}) \in \{+1, -1\}^{2N}$ (balanced since $\Sigma = 0$). For every clause $c_j \in C$, since $x_{c_j} = +1$, $x|_C = +1$, $\sum_{z \in Z_+ \cup Z_-} x_z = 0$, and $\Sigma = 0$:
- If $c_j \in C_+$: $\sigma_x(c_j) = b_{c_j} - (M - 1) + 2s \sum_{i \in c_j} x_i = 2s\bigl(3 + \sum_{i \in c_j} x_i\bigr)$. If all three variables in $c_j$ had $x_i = -1$, then $\sigma_x(c_j) = 0 < t$, contradiction. Thus at least one variable in $c_j$ is $+1$ (true).
- If $c_j \in C_-$: $\sigma_x(c_j) = b_{c_j} - (M - 1) - 2s \sum_{i \in c_j} x_i = 2s\bigl(3 - \sum_{i \in c_j} x_i\bigr)$. If all three variables in $c_j$ had $x_i = +1$, then $\sigma_x(c_j) = 0 < t$, contradiction. Thus at least one variable in $c_j$ is $-1$ (false).

Hence $\alpha$ is a balanced satisfying assignment of $\Phi$.

---

### Claim ($\Leftarrow$): If $\Phi$ has a balanced satisfying assignment $\alpha \in \{+1, -1\}^{2N}$, then $\exists A^* \subseteq V$ with $\delta(S(G, A^*)) \ge \lceil n/2 \rceil + k$.

Define $x \in \{+1, -1\}^V$ by $x|_{P^+} = +1$, $x|_{P^-} = -1$, $x|_{Q \cup A \cup C} = +1$, $x|_{Z_+} = -1$, $x|_{Z_-} = +1$, and $x|_{V_i} = \alpha_i$ for $i \in \{1, \dots, 2N\}$; let $A^* := \{v \in V : x_v = -1\}$. Since $\sum_{i=1}^{2N} \alpha_i = 0$ and $\sum_{z \in Z_+ \cup Z_-} x_z = 0$, we verify $\sigma_x(v) \ge t$ for every $v \in V$:

- **$p^+ \in P^+$ (and $p^- \in P^-$ by exact anti-twin symmetry):**
  $$\sigma_x(p^+) = (L - 1) + L + Q_{\mathrm{sz}} + R + s \sum_{i=1}^{2N} \alpha_i + M + 0 = 2L - 1 + Q_{\mathrm{sz}} + R + M \ge 2L - 1 > t.$$
- **$q \in Q$:**
  $$\sigma_x(q) = 2L - (Q_{\mathrm{sz}} - 1) + R - \sum_{u \in U} x_u \ge K_Q + 1 + R - U_{\mathrm{sz}} = R + t + 3 > t.$$
- **$a \in A$:**
  $$\sigma_x(a) = 2L + Q_{\mathrm{sz}} - (R - 1) + \sum_{u \in U} x_u B(a, u) \ge 4L - K_Q - R + 1 - U_{\mathrm{sz}} = 3L + t + 11 > t.$$
- **$u \in V_i$:**
  $$\sigma_x(u) = x_i b_u + (s - 1) - s x_i (0 - x_i) + x_i d_i + 0 = (2s - 1) + x_i (b_u + d_i) \ge 2s - 2 = 4mK + 2M + 2t + 6 > t.$$
- **$c_j \in C$:**
  If $c_j \in C_+$, then at least one $i \in c_j$ has $\alpha_i = +1$, so $\sum_{i \in c_j} \alpha_i \ge -1$ and $\sigma_x(c_j) = 2s(3 + \sum_{i \in c_j} \alpha_i) \ge 4s > t$.
  If $c_j \in C_-$, then at least one $i \in c_j$ has $\alpha_i = -1$, so $\sum_{i \in c_j} \alpha_i \le +1$ and $\sigma_x(c_j) = 2s(3 - \sum_{i \in c_j} \alpha_i) \ge 4s > t$.
- **$z \in Z_+^{(r)}$ ($0 \le r \le K - 1$):**
  Since $x_z = -1$, $p_+ = p_- = 0$, $f = 0$, and $\Sigma = 0$,
  $$\sigma_x(z) = (-1)\bigl((-2s + M - 2mK + 2r + 1) - M + (mK - 1) + mK\bigr) = 2s - 2r \ge 2s - 2(K - 1) = 4mK - 2K + 2M + 2t + 10 > t.$$
- **$z \in Z_-^{(r)}$ ($0 \le r \le K - 1$):**
  Since $x_z = +1$, $p_+ = p_- = 0$, $f = 0$, and $\Sigma = 0$,
  $$\sigma_x(z) = (+1)\bigl((2s + M + 2r + 1) - M - (mK - 1) - mK\bigr) = 2s + 2r - 2mK + 2 \ge 2s - 2mK + 2 = 2mK + 2M + 2t + 10 > t.$$

Therefore $\sigma_x(v) \ge t$ for every $v \in V$, i.e., $\delta(S(G, A^*)) \ge \lceil n/2 \rceil + k$. This completes the proof of Theorem 1. $\square$

---

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- **What is proved:** A complete complexity dichotomy for Open Problem 2 (*Parameterization above guaranteed value*, §7, p. 40) of Jelínková–Suchý–Hliněný–Kratochvíl (*DMTCS* **13:2**, 2011) over all fixed integer constants $k \in \mathbb{Z}$: trivially YES (hence in $\mathrm{P}$) for every $k \le -1$, and $\mathrm{NP}$-complete for every $k \ge 0$ (already on odd-order graphs).
- **What is NOT claimed:**
  1. It does **not** settle Open Problem 1 (switching to a $k$-degenerate graph) or Open Problem 3 (complexity dichotomy for switching to an $H$-free graph) from the same section.
  2. For $k \ge 1$ restricted to **even**-order input graphs, we do not claim $\mathrm{NP}$-completeness (though for $k = 0$ on even-order graphs it is trivially YES, proved above).
  3. The finite checks in `verify.py` verify the `3-SAT -> Monotone-3-SAT` gadget truth tables, the exhaustive threshold-block obstruction on `Z_+` and `Z_-` (including arbitrary non-monochromatic assignments inside each `Z_\pm^{(r)}`), the lock inequalities, exact parity, and vertex scores on constructed instances (including full explicit adjacency-matrix Seidel switching for the smallest witness); they do not replace the general proof above.
