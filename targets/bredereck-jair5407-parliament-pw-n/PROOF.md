# Possible Winner for the Amendment Procedure Is $\mathsf{NP}$-Complete for Every Fixed $n \ge 9$ Voters

## Main Theorem

Recall the **amendment procedure** (Bredereck, Chen, Niedermeier, and Walsh, *JAIR* **59** (2017), 133–173, Definition 3, p. 140) on a finite set $A$ of $m$ alternatives, a profile $P = (A, V, (\succ_1, \dots, \succ_n))$ of $n$ voters with partial orders $\succ_i$ (reflexive, antisymmetric, transitive) on $A$, and a linear agenda $L : a_1 \triangleright a_2 \triangleright \dots \triangleright a_m$:
- Set $b_1 := a_1$.
- For $i = 2, \dots, m$, set $b_i := b_{i-1}$ if $|\{v \in V : b_{i-1} \succ'_v a_i\}| > n/2$, and $b_i := a_i$ otherwise.
- The winner is $b_m$.

In **Possible Winner** (Section 6, p. 153), given $(P, p, B)$ with $p \in A$ and partial agenda $B$, we ask whether there exist linear orders $\succ'_i \supseteq \succ_i$ ($i = 1, \dots, n$) and a linear order $L \supseteq B$ such that $p$ is the amendment winner of $((A, V, (\succ'_1, \dots, \succ'_n)), L)$.

**Theorem 1.**
1. For every fixed **odd** integer $n \ge 9$, Possible Winner for the amendment procedure is $\mathsf{NP}$-complete, even when the input agenda $B$ is already a linear order and voters are unweighted. *(Since $n$ is odd, ties never occur, so this holds under every tie-breaking convention.)*
2. For every fixed **even** integer $n \ge 10$, Possible Winner for the amendment procedure (under Definition 3's literal tie-breaking rule: strict majority for the incumbent $b_{i-1}$, otherwise the challenger $a_i$) is $\mathsf{NP}$-complete, even when $B$ is already a linear order and voters are unweighted.
3. Consequently, Possible Winner for the amendment procedure is **para-$\mathsf{NP}$-complete** parameterized by the number $n$ of voters (hence not in $\mathsf{XP}$ and not $\mathsf{FPT}$ unless $\mathsf{P} = \mathsf{NP}$).

*(Scope note: This settles the amendment procedure half of the open question in Section 7, p. 169 of JAIR 59. The parameterized complexity of Possible Winner for the successive procedure with respect to $n$, as well as the threshold $n \le 8$ for the amendment procedure, are not claimed here.)*

---

## 1. Membership in $\mathsf{NP}$

As noted in Section 6 (p. 153) of *JAIR* **59**, one nondeterministically guesses linear completions $\succ'_1, \dots, \succ'_n$ of the voters' partial orders (and a linear completion $L$ of $B$), then simulates the $m - 1$ pairwise rounds of Definition 3 in polynomial time $O(n m)$.

---

## 2. Reduction from $\mathsf{3\text{-}SAT}$

Let $\varphi$ be any $\mathsf{3\text{-}SAT}$ formula with $N \ge 1$ variables $x_0, \dots, x_{N-1}$ and $M \ge 1$ clauses $C_0, \dots, C_{M-1}$, where each clause $C_j = (\ell_{j,0} \vee \ell_{j,1} \vee \ell_{j,2})$ is a disjunction of $3$ literal occurrences (repeated variables or literals within a clause are allowed without modification).

### 2.1. Index Set and Directed Constraint Graphs $H_1, H_2$

Set $K := 2N + 3M$, and label the index set $I := \{0, 1, \dots, K - 1\}$ as follows:
- For each variable $i \in \{0, \dots, N - 1\}$: $t_i^+ := 2i$ and $t_i^- := 2i + 1$.
- For each clause $j \in \{0, \dots, M - 1\}$ and position $r \in \{0, 1, 2\}$: $w_{j, r} := 2N + 3j + r$.

All $K$ indices are pairwise distinct. Define two loopless directed graphs $H_1 = (I, E_1)$ and $H_2 = (I, E_2)$ on vertex set $I$:
1. **Variable $2$-cycles** (for each $i \in \{0, \dots, N - 1\}$): add $(t_i^+, t_i^-)$ and $(t_i^-, t_i^+)$ to both $E_1$ and $E_2$.
2. **Literal-copy $2$-cycles** (for each $j \in \{0, \dots, M - 1\}$ and $r \in \{0, 1, 2\}$):
   - if $\ell_{j, r} = x_i$, add $(t_i^-, w_{j, r})$ and $(w_{j, r}, t_i^-)$ to both $E_1$ and $E_2$;
   - if $\ell_{j, r} = \neg x_i$, add $(t_i^+, w_{j, r})$ and $(w_{j, r}, t_i^+)$ to both $E_1$ and $E_2$.
3. **Clause $3$-cycles** (for each $j \in \{0, \dots, M - 1\}$): add $(w_{j, 0}, w_{j, 1})$, $(w_{j, 1}, w_{j, 2})$, and $(w_{j, 2}, w_{j, 0})$ to $E_1$ only.

Observe that neither $H_1$ nor $H_2$ contains any self-loop.

### 2.2. Candidates, Linear Agenda, and Voters

Define the candidate set $A$ of size $m := 2K + 1 = 4N + 6M + 1$:
$$A := \{p_0, q_0, p_1, q_1, \dots, p_{K-1}, q_{K-1}, p\},$$
with the **linear** agenda
$$L = B : \quad p_0 \triangleright q_0 \triangleright p_1 \triangleright q_1 \triangleright \dots \triangleright p_{K-1} \triangleright q_{K-1} \triangleright p.$$
The distinguished candidate is $p$.

Fix $n \ge 9$, and write
- $n = 9 + 2r$ with $r \ge 0$ if $n$ is odd (set $x_{\mathrm{cnt}} := 3 + r$), or
- $n = 10 + 2r$ with $r \ge 0$ if $n$ is even (set $x_{\mathrm{cnt}} := 4 + r$).

Define the following $n$ voters:
1. **Group $X$ ($x_{\mathrm{cnt}}$ voters, complete linear order):**
   $$p_0 \succ p_1 \succ q_0 \succ p_2 \succ q_1 \succ \dots \succ p_{K-1} \succ q_{K-2} \succ p \succ q_{K-1}.$$
   *(Explicitly: $p_0$, followed by $(p_t, q_{t-1})$ for $t = 1, \dots, K - 1$, followed by $p$, followed by $q_{K-1}$.)*
2. **Group $Y$ ($2$ voters, complete linear order):**
   $$q_0 \succ p_0 \succ q_1 \succ p_1 \succ \dots \succ q_{K-1} \succ p_{K-1} \succ p.$$
3. **Group $Z$ ($2$ voters, complete linear order):**
   $$p \succ q_{K-1} \succ p_{K-1} \succ q_{K-2} \succ p_{K-2} \succ \dots \succ q_0 \succ p_0.$$
4. **Group $R$ ($r$ voters, exact reverse of $X$):**
   $$q_{K-1} \succ p \succ q_{K-2} \succ p_{K-1} \succ \dots \succ q_0 \succ p_1 \succ p_0.$$
5. **Two partial-order voters $v_1, v_2$:** For $c \in \{1, 2\}$, define
   $$\succ_c \;:=\; \{(a, a) : a \in A\} \;\cup\; \{(p_u, q_v) : (u, v) \in E_c\}.$$

Check total voter count: $x_{\mathrm{cnt}} + 2 + 2 + r + 2 = 9 + 2r$ (odd) or $10 + 2r$ (even), matching $n$.

**Validity of $\succ_1, \succ_2$:** The sets $\{p_u : u \in I\}$, $\{q_v : v \in I\}$, and $\{p\}$ are pairwise disjoint. Every non-reflexive pair in $\succ_c$ goes from $\{p_u\}$ to $\{q_v\}$, so there are no pairs $(a, b), (b, c)$ with $a \ne b \ne c$. Thus $\succ_c$ is automatically reflexive, antisymmetric, and transitive (a valid partial order of height $1$).

**Polynomial size:** $|A| = 4N + 6M + 1$, $|V| = n$ (fixed constant), $|E_1| = 2N + 9M$, $|E_2| = 2N + 6M$. The construction runs in time polynomial in $N + M$.

---

## 3. Two Key Lemmas

**Lemma 3.1 (Forced alternating winner sequence).** Let $\succ'_1 \supseteq \succ_1$ and $\succ'_2 \supseteq \succ_2$ be any linear completions of $v_1$ and $v_2$, and for $c \in \{1, 2\}$ define
$$S_c := \{t \in I : q_t \succ'_c p_t\}, \qquad B_c := I \setminus S_c = \{t \in I : p_t \succ'_c q_t\}.$$
Then $p$ is the amendment winner of the completed profile under $L$ **if and only if** $B_1 \cap B_2 = \emptyset$ (equivalently, $S_1 \cup S_2 = I$).

*Proof.* First tally the votes contributed by the fixed voters $X, Y, Z, R$ (total $n - 2$ voters). Notice that each pair of one voter from $X$ and one from $R$ contributes exactly $+1$ vote to every ordering of every pair of candidates; thus the fixed voters contribute $x_{\mathrm{cnt}} - r$ voters of type $X$, $2$ of type $Y$, $2$ of type $Z$, and $r$ balanced $(X, R)$ pairs. Let $\tau_{\mathrm{inc}}$ be the minimum vote count needed for an incumbent $b_{i-1}$ to beat a challenger $a_i$ (namely $\tau_{\mathrm{inc}} = 5 + r$ when $n = 9 + 2r$, and $\tau_{\mathrm{inc}} = 6 + r$ when $n = 10 + 2r$), and let $\tau_{\mathrm{ch}}$ be the minimum vote count needed for a challenger $a_i$ to beat an incumbent $b_{i-1}$ (namely $\tau_{\mathrm{ch}} = 5 + r$ in **both** cases!).

Check every relevant pairwise vote count from the fixed voters alone:
1. For all $0 \le t < s \le K - 1$, $p_t$ precedes $p_s$ in $X$ and $Y$: votes for $p_t \succ p_s$ from fixed voters $= (x_{\mathrm{cnt}} - r) + 2 + r = x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$. Thus $p_t$ **always** defeats $p_s$ as incumbent.
2. For all $0 \le t < s \le K - 1$, $p_t$ precedes $q_s$ in $X$ and $Y$: votes for $p_t \succ q_s$ from fixed voters $= x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$. Thus $p_t$ **always** defeats $q_s$ as incumbent.
3. For all $0 \le t \le K - 1$, $p_t$ precedes $p$ in $X$ and $Y$: votes for $p_t \succ p$ from fixed voters $= x_{\mathrm{cnt}} + 2 = \tau_{\mathrm{inc}}$. Thus $p_t$ **always** defeats $p$ as incumbent.
4. For all $0 \le t \le K - 2$, $p_{t+1}$ precedes $q_t$ in $X$ and $Z$: votes for $p_{t+1} \succ q_t$ from fixed voters $= (x_{\mathrm{cnt}} - r) + 2 + r = x_{\mathrm{cnt}} + 2 \ge \tau_{\mathrm{ch}}$. Thus $p_{t+1}$ **always** defeats $q_t$ as challenger.
5. $p$ precedes $q_{K-1}$ in $X$ and $Z$: votes for $p \succ q_{K-1}$ from fixed voters $= x_{\mathrm{cnt}} + 2 \ge \tau_{\mathrm{ch}}$. Thus $p$ **always** defeats $q_{K-1}$ as challenger.
6. For all $0 \le t \le K - 1$, $q_t$ precedes $p_t$ in $Y$ and $Z$, while $p_t$ precedes $q_t$ in $X$: fixed voters give $q_t \succ p_t$ exactly $2 + 2 + r = 4 + r$ votes, and give $p_t \succ q_t$ exactly $x_{\mathrm{cnt}}$ votes. Adding $v_1, v_2$:
   - total votes for $q_t \succ p_t$ equals $4 + r + |\{c \in \{1, 2\} : t \in S_c\}|$;
   - challenger $q_t$ defeats incumbent $p_t$ iff $4 + r + |\{c : t \in S_c\}| \ge \tau_{\mathrm{ch}} = 5 + r$, i.e., iff $|\{c : t \in S_c\}| \ge 1$, i.e., iff $t \in S_1 \cup S_2$!

Now trace the rounds of Definition 3:
- If $S_1 \cup S_2 = I$: round $1$ gives $b_1 = p_0$. By induction on $t = 0, \dots, K - 1$, entering round $2t + 2$ with incumbent $b_{2t+1} = p_t$, property (6) gives $b_{2t+2} = q_t$ (since $t \in S_1 \cup S_2$); then in round $2t + 3$, property (4) (for $t < K - 1$) gives $b_{2t+3} = p_{t+1}$, and property (5) (for $t = K - 1$) gives $b_{2K+1} = p$. Thus $p$ wins.
- If $S_1 \cup S_2 \ne I$: let $t^*$ be the smallest index in $I \setminus (S_1 \cup S_2) = B_1 \cap B_2$. By the same induction, $b_{2t^*+1} = p_{t^*}$. In round $2t^* + 2$, since $t^* \notin S_1 \cup S_2$, property (6) ensures $p_{t^*}$ defeats $q_{t^*}$, so $b_{2t^*+2} = p_{t^*}$. By properties (1)–(3), $p_{t^*}$ then defeats every remaining alternative $p_s, q_s$ ($s > t^*$) and $p$ as incumbent. Thus $b_{2K+1} = p_{t^*} \ne p$, so $p$ loses. $\square$

**Lemma 3.2 (Exact cycle equivalence).** For $c \in \{1, 2\}$ and any subset $S_c \subseteq I$, the directed graph
$$G_c(S_c) := \{(p_u, q_v) : (u, v) \in E_c\} \;\cup\; \{(q_t, p_t) : t \in S_c\}$$
on $A \setminus \{p\}$ is acyclic **if and only if** the induced subgraph $H_c[S_c]$ is acyclic.

*Proof.* ($\Rightarrow$) Any directed cycle $u_0 \to u_1 \to \dots \to u_\ell = u_0$ ($\ell \ge 2$) in $H_c[S_c]$ yields the directed cycle $p_{u_0} \to q_{u_1} \to p_{u_1} \to q_{u_2} \to \dots \to q_{u_0} \to p_{u_0}$ in $G_c(S_c)$.

($\Leftarrow$) Suppose $G_c(S_c)$ contains a directed cycle $\Gamma$. In $G_c(S_c)$, every arc leaving a $p$-vertex enters a $q$-vertex via some $(u, v) \in E_c$, and every arc leaving a $q$-vertex $q_v$ exists only if $v \in S_c$ and enters $p_v$. Thus $\Gamma$ alternates strictly between $p$-vertices and $q$-vertices, and every $q_v$ on $\Gamma$ satisfies $v \in S_c$; hence the corresponding sequence of indices $u_0 \to u_1 \to \dots \to u_\ell = u_0$ lies entirely in $S_c$ and forms a directed cycle in $H_c[S_c]$ (with $\ell \ge 2$ since $H_c$ has no self-loops). $\square$

---

## 4. Correctness of the Reduction ($\varphi \in \mathsf{3\text{-}SAT} \iff$ $p$ Is a Possible Winner)

**($\Rightarrow$)** Suppose $\tau : \{x_0, \dots, x_{N-1}\} \to \{\mathrm{True}, \mathrm{False}\}$ satisfies $\varphi$. Define
$$B_1 := \{t_i^+ : \tau(x_i) = \mathrm{True}\} \;\cup\; \{t_i^- : \tau(x_i) = \mathrm{False}\} \;\cup\; \{w_{j, r} : \tau \text{ satisfies } \ell_{j, r}\},$$
and set $S_1 := I \setminus B_1$, $B_2 := S_1$, and $S_2 := B_1$. Then $S_1 \cup S_2 = I$ (so $B_1 \cap B_2 = \emptyset$).

Check acyclicity of $H_1[S_1]$ and $H_2[S_2]$:
- Every variable $2$-cycle $\{t_i^+, t_i^-\}$ has exactly one endpoint in $B_1$ and the other in $S_1$.
- Every literal-copy $2$-cycle $\{t_i^-, w_{j, r}\}$ (for $\ell_{j, r} = x_i$) has $w_{j, r} \in B_1 \iff \tau(x_i) = \mathrm{True} \iff t_i^- \in S_1$, so exactly one endpoint is in $B_1$ and the other is in $S_1$.
- Every literal-copy $2$-cycle $\{t_i^+, w_{j, r}\}$ (for $\ell_{j, r} = \neg x_i$) has $w_{j, r} \in B_1 \iff \tau(x_i) = \mathrm{False} \iff t_i^+ \in S_1$, so again exactly one endpoint is in $B_1$ and the other is in $S_1$.

Hence **no** $2$-cycle edge lies in either $H_1[S_1]$ or $H_2[S_2]$:
- $H_2[S_2]$ contains zero edges, so it is acyclic.
- $H_1[S_1]$ contains only edges from the vertex-disjoint clause $3$-cycles $(w_{j, 0} \to w_{j, 1} \to w_{j, 2} \to w_{j, 0})$. Because $\tau$ satisfies each clause $C_j$, at least one $w_{j, r}$ belongs to $B_1$ (and thus not to $S_1$), so each clause contributes at most $2$ vertices (no $3$-cycle) to $H_1[S_1]$. Hence $H_1[S_1]$ is acyclic.

By Lemma 3.2, for each $c \in \{1, 2\}$, $G_c(S_c)$ is a DAG on $A \setminus \{p\}$. Taking any topological ordering of $G_c(S_c)$ (and placing $p$ arbitrarily) yields a linear order $\succ'_c$ extending $\succ_c$ with $q_t \succ'_c p_t$ for all $t \in S_c$. (Thus $S_c \subseteq \{t : q_t \succ'_c p_t\}$, so the actual sets $S'_c = \{t : q_t \succ'_c p_t\}$ still satisfy $S'_1 \cup S'_2 \supseteq S_1 \cup S_2 = I$.) By Lemma 3.1, $p$ is the amendment winner.

**($\Leftarrow$)** Suppose linear completions $\succ'_1 \supseteq \succ_1$ and $\succ'_2 \supseteq \succ_2$ make $p$ the amendment winner under $L$. Define $S_c := \{t \in I : q_t \succ'_c p_t\}$ and $B_c := I \setminus S_c$ for $c \in \{1, 2\}$.
- By Lemma 3.1, $B_1 \cap B_2 = \emptyset$.
- Because $G_c(S_c) \subseteq \succ'_c$ and $\succ'_c$ is a strict linear order, $G_c(S_c)$ is acyclic; by Lemma 3.2, $H_c[S_c]$ is acyclic, so **$B_c$ contains at least one vertex of every directed cycle in $H_c$**.

For every variable $i \in \{0, \dots, N - 1\}$, $\{t_i^+, t_i^-\}$ is a $2$-cycle in both $H_1$ and $H_2$, so $|B_1 \cap \{t_i^+, t_i^-\}| \ge 1$ and $|B_2 \cap \{t_i^+, t_i^-\}| \ge 1$. Since $B_1 \cap B_2 = \emptyset$, **exactly one** of $t_i^+, t_i^-$ belongs to $B_1$ and the other belongs to $B_2$. Define the truth assignment $\tau$ by setting
$$\tau(x_i) := \mathrm{True} \iff t_i^+ \in B_1 \qquad (\text{equivalently, } t_i^- \in B_2).$$

For every clause $j \in \{0, \dots, M - 1\}$ and position $r \in \{0, 1, 2\}$:
- If $\ell_{j, r} = x_i$, then $\{t_i^-, w_{j, r}\}$ is a $2$-cycle in both $H_1$ and $H_2$; since $B_1 \cap B_2 = \emptyset$, exactly one of $t_i^-, w_{j, r}$ belongs to $B_1$ and the other to $B_2$. Thus $w_{j, r} \in B_1 \iff t_i^- \in B_2 \iff t_i^+ \in B_1 \iff \tau(x_i) = \mathrm{True}$.
- If $\ell_{j, r} = \neg x_i$, then $\{t_i^+, w_{j, r}\}$ is a $2$-cycle in both $H_1$ and $H_2$; since $B_1 \cap B_2 = \emptyset$, we obtain $w_{j, r} \in B_1 \iff t_i^+ \in B_2 \iff t_i^- \in B_1 \iff \tau(x_i) = \mathrm{False}$.

In both cases, $w_{j, r} \in B_1 \iff \tau$ satisfies $\ell_{j, r}$. Finally, for every clause $C_j$, $(w_{j, 0}, w_{j, 1}, w_{j, 2})$ is a directed $3$-cycle in $H_1$, so $B_1 \cap \{w_{j, 0}, w_{j, 1}, w_{j, 2}\} \ne \emptyset$. Hence at least one literal $\ell_{j, r}$ of $C_j$ is satisfied by $\tau$. Therefore $\tau$ satisfies $\varphi$. $\blacksquare$
