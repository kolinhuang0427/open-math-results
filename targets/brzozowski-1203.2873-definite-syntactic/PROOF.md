# Proof of the Brzozowski–Liu Conjecture on the Syntactic Complexity of Definite Languages

## 1. Exact Problem Statement and Resolution

### Primary Source
- **Paper:** Janusz Brzozowski and David Liu, *"Syntactic Complexity of Finite/Cofinite, Definite, and Reverse Definite Languages"*, `arXiv:1203.2873v2` (2012), `Syn_Definite_revised.tex`, Section 4 (`L450–451`) and Section 5 (`L470–472`); merged with Brzozowski–Li into J. Brzozowski, B. Li, and D. Liu, *"Syntactic complexities of six classes of star-free languages"*, *J. Autom. Lang. Comb.* **17**(2–4):83–105 (2012).
- **Follow-up:** Szabolcs Iván and Judit Nagy-György, *"On Nonpermutational Transformation Semigroups with an Application to Syntactic Complexity"*, `arXiv:1402.7289` (2014) / *Acta Cybernetica* **22**(3):687–701 (2016), `DOI:10.14232/actacyb.22.3.2016.9`.

### Verbatim Conjecture (`arXiv:1203.2873v2`, Section 4, `L450–451`)
> **Conjecture.** Let $L$ be a definite language with state complexity $n > 1$. Then
> $$\sigma(L) \le \lfloor e \cdot (n - 1)! \rfloor,$$
> and if equality holds then
> $$|\Sigma| \ge \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor.$$

### Resolution
**PROVED (AFFIRMATIVELY) FOR ALL $n > 1$.**

Specifically, we prove the following stronger structural results from first principles:
1. **Theorem 1 (Exact Upper Bound and Uniqueness):** For every finite set $Q$ of cardinality $n \ge 1$ and every subsemigroup $S$ of the set $NP_Q$ of non-permutational transformations of $Q$,
   $$|S| \le b_n := \sum_{j=0}^{n-1} \frac{(n - 1)!}{j!},$$
   with equality if and only if $S = B_Q(\prec)$ for some total ordering $\prec$ of $Q$ (equivalently, when $Q = \{1, \dots, n\}$, $S$ is conjugate in the symmetric group $S_n$ to Brzozowski–Liu's semigroup $B_n$). For every $n \ge 2$, $b_n = \lfloor e \cdot (n - 1)! \rfloor$.
2. **Theorem 2 (Exact Minimum Generating Set of $B_n$):**
   - For every $n \ge 3$, $B_n$ has a unique minimum generating set $H_n = B_n \setminus \alpha(C_n)$ (every generating set of $B_n$ contains $H_n$) of exact cardinality
     $$|H_n| = b_n - b_{n-1} = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor.$$
   - For $n = 2$, $B_2 = \{c_1, c_2\}$ has unique minimum generating set $B_2$ of cardinality $2 > 0 = \lfloor e \cdot 1! \rfloor - \lfloor e \cdot 0! \rfloor$. (See Remark 5.1 on this $n = 2$ boundary nuance.)
3. **Corollary 1 (Full Settlement of the Brzozowski–Liu Conjecture):** Both inequalities of the Conjecture hold for every definite language $L \subseteq \Sigma^*$ with state complexity $n > 1$, and the syntactic complexity bound $\sigma(L) = \lfloor e \cdot (n - 1)! \rfloor$ is attained for all $n > 1$ (with exact minimum alphabet size $|H_n| = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ for every $n \ge 3$, and exact minimum alphabet size $2$ for $n = 2$).
4. **Corollary 2 (Generalized Definite Languages):** Combined with Iván and Nagy-György's theorem (`arXiv:1402.7289` / *Acta Cybern.* 2016, Section "Syntactic complexity") that the syntactic complexity of generalized definite languages coincides with that of definite languages, the exact syntactic complexity of generalized definite languages of state complexity $n > 1$ is also $\lfloor e \cdot (n - 1)! \rfloor$.

---

## 2. Preliminaries and Notation

We follow the left-to-right composition convention of Brzozowski–Liu (`Syn_Definite_revised.tex`, Section 2, `L210–228`):
- For a finite nonempty set $Q$, let $T_Q$ denote the full transformation semigroup of all maps $t : Q \to Q$. We write $x t$ for the image of $x \in Q$ under $t$, $X t := \{x t : x \in X\}$ for $X \subseteq Q$, and $t|_X$ for the restriction of $t$ to $X$.
- Composition is written left-to-right: $x(t_1 t_2) := (x t_1) t_2$ for all $x \in Q$ and $t_1, t_2 \in T_Q$.
- For $r \in Q$, let $c_r \in T_Q$ denote the constant transformation $x c_r := r$ for all $x \in Q$.
- A transformation $t \in T_Q$ is **permutational** if there exists a subset $X \subseteq Q$ with $|X| \ge 2$ such that $t|_X$ is a bijection $X \to X$. Otherwise $t$ is **non-permutational**. Let $NP_Q \subseteq T_Q$ denote the set of all non-permutational transformations of $Q$ (and $NP_n := NP_{[n]}$ for $[n] := \{1, 2, \dots, n\}$).
- When $Q = [n]$, we write $t = [i_1, i_2, \dots, i_n]$ for the transformation with $k t = i_k$ ($1 \le k \le n$).
- A language $L \subseteq \Sigma^*$ over a finite nonempty alphabet $\Sigma$ is **definite** if $L = E \cup \Sigma^* F$ for some finite languages $E, F \subseteq \Sigma^*$.
- The **Myhill syntactic congruence** $\approx_L$ on $\Sigma^+$ is defined by
  $$x \approx_L y \iff \forall u, v \in \Sigma^*,\; (u x v \in L \iff u y v \in L).$$
  The **syntactic semigroup** of $L$ is $\Sigma^+ / \approx_L$, and the **syntactic complexity** of $L$ is $\sigma(L) := |\Sigma^+ / \approx_L|$.
- The **state complexity** of a regular language $L$ is the number of states $n = |Q|$ in its minimal deterministic finite automaton (DFA) $\mathcal{D} = (Q, \Sigma, \delta, q_1, F_{\mathcal{D}})$ (where every state in $Q$ is reachable from $q_1$ and no two distinct states are equivalent). For each $w \in \Sigma^+$, let $t_w \in T_Q$ denote the transition transformation $q t_w := \delta(q, w)$, and let $T_L := \{t_w : w \in \Sigma^+\} \subseteq T_Q$ be the **transition semigroup** of $\mathcal{D}$.

### The Brzozowski–Liu Semigroup $B_Q(\prec)$
Given a finite set $Q$ of cardinality $n \ge 1$ equipped with a total ordering $v_1 \prec v_2 \prec \dots \prec v_n$, define for each $k \in \{1, \dots, n\}$
$$B_{Q, k}(\prec) := \bigl\{ t \in T_Q : v_i t \succ v_i \text{ for all } 1 \le i < k, \text{ and } v_i t = v_k \text{ for all } k \le i \le n \bigr\},$$
and set
$$B_Q(\prec) := \bigcup_{k=1}^{n} B_{Q, k}(\prec).$$
When $Q = [n]$ with the standard order $1 < 2 < \dots < n$, this is verbatim Brzozowski–Liu's set $B_n = \bigcup_{k=1}^n B_{n, k}$ (`Syn_Definite_revised.tex`, `L382–384`). Letting $\pi : Q \to [n]$ be the order-preserving bijection $v_i \pi := i$, we have $v_i (\pi t \pi^{-1}) = (i t)\pi^{-1} = v_{i t}$, so $B_Q(\prec) = \pi B_n \pi^{-1}$; in particular, when $Q = [n]$, $B_Q(\prec)$ is conjugate to $B_n$ in the symmetric group $S_n$.

Define the integer sequence $(b_n)_{n \ge 1}$ recursively by
$$b_1 := 1, \qquad b_n := (n - 1) b_{n-1} + 1 \quad (n \ge 2).$$

---

## 3. Core Lemmas

### Lemma 1 (Non-permutational Transformations and Definite Languages)
1. Let $Q$ be a finite nonempty set of cardinality $n \ge 1$, and let $t \in T_Q$. Then $t \in NP_Q$ if and only if $t$ has a unique fixed point $r \in Q$ and $t^{n-1} = c_r$ (with $t^0 := \mathrm{id}_Q$ when $n = 1$).
2. Let $L = E \cup \Sigma^* F \subseteq \Sigma^*$ be a definite language with minimal DFA $\mathcal{D} = (Q, \Sigma, \delta, q_1, F_{\mathcal{D}})$ ($|Q| = n \ge 1$). Then the map $w \mapsto t_w$ induces a semigroup isomorphism $\Sigma^+ / \approx_L \xrightarrow{\sim} T_L$, so $\sigma(L) = |T_L|$, and $T_L$ is a subsemigroup of $NP_Q$ generated by $\{t_a : a \in \Sigma\}$.

**Proof.**
*(1)* ($\Leftarrow$) Suppose $t^{n-1} = c_r$ is constant. If $X \subseteq Q$ has $|X| \ge 2$ and $t|_X$ is a bijection $X \to X$, then $t^{n-1}|_X = (t|_X)^{n-1}$ is also a bijection $X \to X$, whence $|X t^{n-1}| = |X| \ge 2$, contradicting $t^{n-1} = c_r$. Thus $t \in NP_Q$.

($\Rightarrow$) Suppose $t \in NP_Q$. Consider the functional directed graph on $Q$ with edges $x \to x t$. Because $Q$ is finite and every vertex has out-degree $1$, every directed walk eventually enters a directed cycle, and the union $C \subseteq Q$ of all vertices lying on directed cycles is nonempty and satisfies $t|_C : C \to C$ bijectively. Since $t \in NP_Q$, we must have $|C| = 1$, say $C = \{r\}$. Then $r$ is the unique fixed point of $t$ (any two distinct fixed points would form a $2$-element subset permuted by $t$). For $n = 1$, $t^0 = \mathrm{id}_Q = c_r$. For $n \ge 2$, fix any $x \in Q$ and consider the $n$ elements $x, x t, x t^2, \dots, x t^{n-1}$. If $x t^{n-1} \neq r$, then none of these $n$ elements can equal $r$ (since $r t = r$), so all $n$ elements lie in $Q \setminus \{r\}$, which has size $n - 1$. By the pigeonhole principle, $x t^i = x t^j$ for some $0 \le i < j \le n - 1$, yielding a directed cycle $\{x t^i, \dots, x t^{j-1}\}$ disjoint from $\{r\}$, contradicting $C = \{r\}$. Therefore $x t^{n-1} = r$ for every $x \in Q$, i.e., $t^{n-1} = c_r$.

*(2)* For any $x, y \in \Sigma^+$, since every state $q \in Q$ is reachable from $q_1$ by some word $u \in \Sigma^*$ and any two distinct states are distinguished by some word $v \in \Sigma^*$:
$$\begin{aligned}
x \approx_L y
&\iff \forall u, v \in \Sigma^*,\; \bigl(\delta(q_1, u x v) \in F_{\mathcal{D}} \iff \delta(q_1, u y v) \in F_{\mathcal{D}}\bigr) \\
&\iff \forall q \in Q,\; \forall v \in \Sigma^*,\; \bigl(\delta(q t_x, v) \in F_{\mathcal{D}} \iff \delta(q t_y, v) \in F_{\mathcal{D}}\bigr) \\
&\iff \forall q \in Q,\; q t_x = q t_y \iff t_x = t_y.
\end{aligned}$$
Since $t_{x y} = t_x t_y$, the surjective homomorphism $w \mapsto t_w$ from $\Sigma^+$ onto $T_L$ factors through a semigroup isomorphism $\Sigma^+ / \approx_L \xrightarrow{\sim} T_L$, so $\sigma(L) = |T_L|$, and $T_L$ is generated by $\{t_a : a \in \Sigma\}$.

To prove $T_L \subseteq NP_Q$, let $M := \max(\{0\} \cup \{|z| : z \in E \cup F\})$, and suppose for contradiction that some $w \in \Sigma^+$ has $t_w \notin NP_Q$. Then there exists $X \subseteq Q$ with $|X| \ge 2$ such that $t_w|_X$ is a permutation of $X$; let $d \ge 1$ be its order in $\mathrm{Sym}(X)$, so $x t_w^d = x$ for all $x \in X$. Pick distinct $p, q \in X$. By minimality of $\mathcal{D}$, there exist $u_1, u_2, v \in \Sigma^*$ such that $\delta(q_1, u_1) = p$, $\delta(q_1, u_2) = q$, and exactly one of $\delta(p, v), \delta(q, v)$ lies in $F_{\mathcal{D}}$. Since $|w| \ge 1$, choose an integer $r \ge 1$ with $r d |w| > M$, and set $s := w^{r d} v$. Then $|s| \ge r d |w| > M$, so:
- $|u_1 s| > M$ and $|u_2 s| > M$, hence $u_1 s \notin E$ and $u_2 s \notin E$;
- every $z \in F$ satisfies $|z| \le M < |s|$, so $z$ is a suffix of $u_1 s$ iff $z$ is a suffix of $s$ iff $z$ is a suffix of $u_2 s$.
Consequently, $u_1 s \in L \iff u_2 s \in L$. On the other hand,
$$\delta(q_1, u_1 s) = \delta(p t_w^{r d}, v) = \delta(p, v) \qquad\text{and}\qquad \delta(q_1, u_2 s) = \delta(q t_w^{r d}, v) = \delta(q, v),$$
so exactly one of $u_1 s, u_2 s$ is accepted by $\mathcal{D}$, a contradiction. Hence $T_L \subseteq NP_Q$. $\square$

---

### Lemma 2 (Pair-DAG Sink Lemma)
Let $Q$ be a finite set with $|Q| \ge 2$, and let $S \subseteq NP_Q$ be a (possibly empty) subsemigroup of $T_Q$. Then there exist two distinct elements $u, v \in Q$ such that
$$u f = v f \qquad \text{for every } f \in S.$$

**Proof.**
Construct a finite directed graph $\mathcal{P}(S) = (V, E)$ with vertex set $V := \binom{Q}{2}$ (the set of $2$-element subsets of $Q$, which is finite and nonempty since $|Q| \ge 2$) and directed edges
$$(\{x, y\}, \{x', y'\}) \in E \iff \exists f \in S \text{ such that } x f \neq y f \text{ and } \{x f, y f\} = \{x', y'\}.$$
(Self-loops $(\{x, y\}, \{x, y\})$ are permitted in $E$.)

We claim that $\mathcal{P}(S)$ contains no directed cycles of any length $k \ge 1$ (including self-loops $k = 1$). Suppose for contradiction that
$$P_0 \to P_1 \to \dots \to P_k = P_0 \qquad (k \ge 1)$$
is a directed cycle in $\mathcal{P}(S)$. By definition of $E$, there exist $f_1, \dots, f_k \in S$ such that $P_{i-1} f_i = P_i$ for each $i = 1, \dots, k$. Let $h := f_1 f_2 \cdots f_k$. Since $S$ is closed under composition, $h \in S \subseteq NP_Q$. By induction on $i$, $P_0(f_1 \cdots f_i) = P_i$, so $P_0 h = P_k = P_0$. Because $|P_0| = 2$, $h|_{P_0}$ is a surjective map from the $2$-element set $P_0$ onto itself, hence a bijection of $P_0$. This contradicts $h \in NP_Q$.

Thus $\mathcal{P}(S)$ is a finite nonempty directed acyclic graph, so it possesses at least one sink vertex $\{u, v\} \in \binom{Q}{2}$ of out-degree $0$ (for example, the last vertex of a directed path of maximum length). By definition of $E$, having out-degree $0$ means that no $f \in S$ can satisfy $u f \neq v f$; therefore $u f = v f$ for all $f \in S$. $\square$

---

### Lemma 3 (Global Bipartition and First-Sink Lemma)
Let $Q$ be a finite set of cardinality $n \ge 3$, and let $S \subseteq NP_Q$ be a (possibly empty) subsemigroup of $T_Q$. Then there exist a bipartition $Q = L \sqcup R$ into nonempty disjoint subsets $L, R$ and two distinct elements $u_0, v_0 \in L$ (in particular $|L| \ge 2$) such that:
1. For every $f \in S$, either $Q f \subseteq L$ or $Q f \subseteq R$;
2. For every $f \in S$, $u_0 f = v_0 f$.

**Proof.**
We recursively construct partitions $\Pi_0, \Pi_1, \dots, \Pi_{n-2}$ of $Q$ such that for each $t \in \{0, 1, \dots, n - 2\}$:
- $|\Pi_t| = n - t$;
- every $f \in S$ *respects* $\Pi_t$, meaning that for every block $B \in \Pi_t$ there exists a (unique) block $B' \in \Pi_t$ with $B f \subseteq B'$.

*Initialization ($t = 0$):* Set $\Pi_0 := \{\{x\} : x \in Q\}$. Clearly $|\Pi_0| = n$ and every $f \in S$ respects $\Pi_0$.

*Inductive step ($0 \le t \le n - 3$):* Assume $\Pi_t$ has been constructed with $|\Pi_t| = n - t \ge 3$ and is respected by every $f \in S$. Each $f \in S$ induces a well-defined quotient transformation $\bar{f}^{(t)} : \Pi_t \to \Pi_t$, where $\bar{f}^{(t)}(B)$ is the unique block of $\Pi_t$ containing $B f$. For any $f, g \in S$ and $B \in \Pi_t$,
$$B(fg) = (B f) g \subseteq \bigl(\bar{f}^{(t)}(B)\bigr) g \subseteq \bar{g}^{(t)}\bigl(\bar{f}^{(t)}(B)\bigr) = \bigl(\bar{f}^{(t)} \bar{g}^{(t)}\bigr)(B),$$
so $\overline{fg}^{(t)} = \bar{f}^{(t)} \bar{g}^{(t)}$. Hence $S^{(t)} := \{\bar{f}^{(t)} : f \in S\}$ is a subsemigroup of $T_{\Pi_t}$.

Moreover, $S^{(t)} \subseteq NP_{\Pi_t}$. Indeed, for any $f \in S \subseteq NP_Q$, Lemma 1(1) gives $r \in Q$ with $f^{n-1} = c_r$. Let $B_r \in \Pi_t$ be the unique block containing $r$. Since $\overline{f^{n-1}}^{(t)} = (\bar{f}^{(t)})^{n-1}$ and $B f^{n-1} = \{r\} \subseteq B_r$ for every $B \in \Pi_t$, the transformation $(\bar{f}^{(t)})^{n-1}$ is constant on $\Pi_t$ (equal to $c_{B_r}$). If $\bar{f}^{(t)}$ permuted a subset $\mathcal{X} \subseteq \Pi_t$ with $|\mathcal{X}| \ge 2$, then $(\bar{f}^{(t)})^{n-1}|_{\mathcal{X}}$ would also be a bijection on $\mathcal{X}$, contradicting constancy. Hence $\bar{f}^{(t)} \in NP_{\Pi_t}$.

Since $|\Pi_t| = n - t \ge 3 \ge 2$, Lemma 2 applied to $S^{(t)} \subseteq NP_{\Pi_t}$ yields two distinct blocks $U_t, V_t \in \Pi_t$ such that
$$\bar{f}^{(t)}(U_t) = \bar{f}^{(t)}(V_t) \qquad \text{for all } f \in S.$$
Define $\Pi_{t+1} := (\Pi_t \setminus \{U_t, V_t\}) \cup \{U_t \cup V_t\}$. Then $|\Pi_{t+1}| = |\Pi_t| - 1 = n - (t + 1)$. Every $f \in S$ still respects $\Pi_{t+1}$: for $B \in \Pi_t \setminus \{U_t, V_t\}$, $B f$ lies in a single block of $\Pi_t$ and hence in a single block of the coarser partition $\Pi_{t+1}$; and for the merged block $U_t \cup V_t$, both $U_t f$ and $V_t f$ lie in the same block $\bar{f}^{(t)}(U_t) = \bar{f}^{(t)}(V_t) \in \Pi_t$, so $(U_t \cup V_t) f$ also lies in a single block of $\Pi_{t+1}$.

*Termination ($t = n - 2$):* We arrive at a $2$-block partition $\Pi_{n-2}$ of $Q$ respected by every $f \in S$. At step $t = 0$, the merged singleton blocks were $U_0 = \{u_0\}$ and $V_0 = \{v_0\}$ for distinct $u_0, v_0 \in Q$, and $\bar{f}^{(0)}(\{u_0\}) = \bar{f}^{(0)}(\{v_0\})$ gives $u_0 f = v_0 f$ for all $f \in S$, establishing (2). Since each $\Pi_{t+1}$ coarsens $\Pi_t$ and $\{u_0, v_0\} \in \Pi_1$, both $u_0$ and $v_0$ lie in the same block of $\Pi_{n-2}$. Label the two blocks of $\Pi_{n-2}$ as $L$ and $R$ so that $\{u_0, v_0\} \subseteq L$.

Finally, the induced quotient semigroup $S^{(n-2)} \subseteq NP_{\Pi_{n-2}}$ (shown non-permutational by the exact same constancy argument as above) acts on the $2$-element set $\{L, R\}$. By Lemma 1(1), every element of $NP_{\{L, R\}}$ is constant, so for every $f \in S$ either $\bar{f}^{(n-2)} = c_L$ (meaning $Q f = (L \cup R) f \subseteq L$) or $\bar{f}^{(n-2)} = c_R$ (meaning $Q f \subseteq R$). This establishes (1). $\square$

---

### Lemma 4 (Closed Form, Floor Identity, and Bipartition Inequality for $b_n$)
Recall $b_1 = 1$ and $b_n = (n - 1) b_{n-1} + 1$ for $n \ge 2$.
1. For every integer $n \ge 1$,
   $$b_n = \sum_{j=0}^{n-1} \frac{(n - 1)!}{j!} = \sum_{k=1}^{n} \frac{(n - 1)!}{(n - k)!},$$
   and for every integer $n \ge 2$, $b_n = \lfloor e \cdot (n - 1)! \rfloor$.
2. For all integers $a \ge 1$ and $b \ge 1$,
   $$b_{a+b} > a(a + 1)\cdots(a + b - 1)\, b_a,$$
   with exact identity $b_{a+2} = a(a + 1) b_a + a + 2$ when $b = 2$.
3. For all integers $a \ge 2$ and $b \ge 2$,
   $$a^b b_a + b^{a - 1} b_b < b_{a + b}.$$

**Proof.**
*(1)* By induction on $n \ge 1$: $b_1 = 1 = \frac{0!}{0!}$, and for $n \ge 2$,
$$b_n = (n - 1) \sum_{j=0}^{n-2} \frac{(n - 2)!}{j!} + 1 = \sum_{j=0}^{n-2} \frac{(n - 1)!}{j!} + \frac{(n - 1)!}{(n - 1)!} = \sum_{j=0}^{n-1} \frac{(n - 1)!}{j!}.$$
Substituting $j = n - k$ gives $\sum_{k=1}^n \frac{(n-1)!}{(n-k)!}$. Now let $n \ge 2$ and set $m := n - 1 \ge 1$. Using $e = \sum_{j=0}^{\infty} \frac{1}{j!}$, we have
$$e \cdot m! - b_{m+1} = \sum_{j=m+1}^{\infty} \frac{m!}{j!} = \sum_{r=1}^{\infty} \frac{1}{(m + 1)(m + 2)\cdots(m + r)}.$$
Every term is strictly positive, and for every $r \ge 1$ we have $(m + 1)(m + 2)\cdots(m + r) \ge (m + 1)^r$, with strict inequality for all $r \ge 2$ (as $m + 2 > m + 1$). Therefore
$$0 < e \cdot m! - b_{m+1} < \sum_{r=1}^{\infty} \frac{1}{(m + 1)^r} = \frac{1}{m} \le 1.$$
Since $b_{m+1} \in \mathbb{Z}$, it follows that $b_n = b_{m+1} = \lfloor e \cdot m! \rfloor = \lfloor e \cdot (n - 1)! \rfloor$.

*(2)* Fix $a \ge 1$ and induct on $b \ge 1$. For $b = 1$, $b_{a+1} = a b_a + 1 > a b_a$. For $b = 2$,
$$b_{a+2} = (a + 1) b_{a+1} + 1 = (a + 1)(a b_a + 1) + 1 = a(a + 1) b_a + a + 2 > a(a + 1) b_a.$$
For $b \ge 2 \to b + 1$:
$$b_{a+b+1} = (a + b) b_{a+b} + 1 > (a + b)\, a(a + 1)\cdots(a + b - 1)\, b_a.$$

*(3)* First, if $a = b = 2$, we check directly using $b_2 = 2$ and $b_4 = 16$:
$$2^2 b_2 + 2^{2 - 1} b_2 = 4 \cdot 2 + 2 \cdot 2 = 12 < 16 = b_4.$$
Now suppose $a \ge 2$, $b \ge 2$, and $a + b \ge 5$. Since $b^{a - 1} < b^a$, it suffices to prove the stronger **symmetric** inequality
$$a^b b_a + b^a b_b < b_{a + b} \qquad \text{for all } a, b \ge 2 \text{ with } a + b \ge 5.$$
By symmetry in $(a, b)$, assume without loss of generality that $a \ge b \ge 2$ and $a \ge 3$. We treat three cases:

- **Case 1: $b = 2$ and $a \ge 3$.** Using $b_2 = 2$ and the exact identity $b_{a+2} = a(a + 1) b_a + a + 2$ from part (2), the desired inequality is equivalent to
  $$a^2 b_a + 2^{a+1} < a(a + 1) b_a + a + 2 \iff 2^{a+1} < a b_a + a + 2.$$
  For $a = 3$ ($b_3 = 5$): $2^4 = 16 < 3 \cdot 5 + 3 + 2 = 20$. For $a \ge 4$, we show the stronger bound $2^{a+1} < a b_a$ by induction on $a$: at $a = 4$ ($b_4 = 16$), $2^5 = 32 < 64 = 4 b_4$; and if $2^{a+1} < a b_a$ for some $a \ge 4$, then
  $$2^{a+2} = 2 \cdot 2^{a+1} < 2 a b_a < (a + 1)(a b_a + 1) = (a + 1) b_{a+1}.$$

- **Case 2: $a = b \ge 3$.** Expanding the product $\prod_{j=1}^{a-1}(1 + j/a)$ and dropping all higher-order positive cross terms gives
  $$a(a + 1)\cdots(2a - 1) = a^a \prod_{j=1}^{a-1}\left(1 + \frac{j}{a}\right) > a^a \left(1 + \sum_{j=1}^{a-1} \frac{j}{a}\right) = a^a \left(1 + \frac{a - 1}{2}\right) = a^a \cdot \frac{a + 1}{2} \ge 2 a^a,$$
  since $a \ge 3$. By part (2), $b_{2a} > a(a + 1)\cdots(2a - 1)\, b_a > 2 a^a b_a = a^a b_a + a^a b_a$.

- **Case 3: $a > b \ge 3$.** Expanding $\prod_{j=0}^{b-1}(a + j)$ in powers of $a$, the coefficient of $a^b$ is $1$, the coefficient of $a^{b-1}$ is $\sum_{j=0}^{b-1} j = \frac{b(b - 1)}{2}$, and all lower-degree coefficients are positive (and nonzero since $b \ge 3$). Hence
  $$a(a + 1)\cdots(a + b - 1) - a^b > \frac{b(b - 1)}{2} a^{b - 1}.$$
  Moreover, applying part (2) to $b_a = b_{b + (a - b)}$ (with $a - b \ge 1$) yields
  $$b_a > b(b + 1)\cdots(a - 1)\, b_b \ge b^{a - b} b_b.$$
  Combining these two inequalities with $a > b$ (so $a^{b - 1} > b^{b - 1}$) and $b \ge 3$ (so $\frac{b - 1}{2} \ge 1$), we obtain
  $$b_{a + b} - a^b b_a > \bigl(a(a + 1)\cdots(a + b - 1) - a^b\bigr)\, b_a > \frac{b(b - 1)}{2} a^{b - 1} \cdot b^{a - b} b_b > \frac{b - 1}{2} b^a b_b \ge b^a b_b.$$

In every case $a^b b_a + b^{a-1} b_b < b_{a+b}$. $\square$

---

## 4. Main Structural Theorem: Exact Upper Bound and Uniqueness of $B_n$

### Lemma 5 (Recursive Structure of $B_Q(\prec)$)
Let $Q$ be a finite set of cardinality $n \ge 1$ with a total ordering $v_1 \prec v_2 \prec \dots \prec v_n$.
1. For $n \ge 2$, setting $R := \{v_1\}$ and $L := \{v_2, \dots, v_n\}$ with the restricted ordering $\prec|_L$:
   $$B_Q(\prec) = \{c_{v_1}\} \sqcup \bigl\{ t \in T_Q : v_1 t \in L \text{ and } t|_L \in B_L(\prec|_L) \bigr\}.$$
2. $B_Q(\prec)$ is a subsemigroup of $NP_Q$ of cardinality $b_n$.
3. Every product of $n - 1$ elements of $B_Q(\prec)$ is a constant transformation (for $n = 1$, $B_Q(\prec) = \{c_{v_1}\}$ itself consists solely of a constant transformation).

**Proof.**
*(1)* By definition, $B_{Q, 1}(\prec) = \{c_{v_1}\}$. For $2 \le k \le n$, a transformation $t \in T_Q$ belongs to $B_{Q, k}(\prec)$ iff $v_1 t \succ v_1$ (i.e., $v_1 t \in L$), $v_i t \succ v_i$ for $2 \le i < k$, and $v_i t = v_k$ for $k \le i \le n$; notice the latter two conditions force $L t \subseteq L$ and are identical to $t|_L \in B_{L, k - 1}(\prec|_L)$. Taking the disjoint union over $k = 2, \dots, n$ yields the displayed identity.

*(2)* We induct on $n \ge 1$. For $n = 1$, $B_Q(\prec) = \{c_{v_1}\} = NP_Q$ is a subsemigroup of size $1 = b_1$. For $n \ge 2$, by part (1) and the induction hypothesis:
- **Cardinality:** $|B_Q(\prec)| = 1 + |L| \cdot |B_L(\prec|_L)| = 1 + (n - 1) b_{n - 1} = b_n$.
- **Closure:** For any $s, t \in B_Q(\prec)$:
  - $s c_{v_1} = c_{v_1} \in B_Q(\prec)$;
  - if $t \neq c_{v_1}$, then $c_{v_1} t = c_{v_1 t}$ where $v_1 t = v_k \in L$ for some $k \ge 2$, and $c_{v_k} \in B_{Q, k}(\prec) \subseteq B_Q(\prec)$;
  - if $s, t \neq c_{v_1}$, then $Q s \subseteq L$, $Q t \subseteq L$, and $s|_L, t|_L \in B_L(\prec|_L)$, so $v_1(st) = (v_1 s) t \in L t \subseteq L$ and $(st)|_L = (s|_L)(t|_L) \in B_L(\prec|_L)$ by the induction hypothesis; hence $st \in B_Q(\prec)$.
- **Non-permutationality:** Clearly $c_{v_1} \in NP_Q$. If $t \in B_Q(\prec) \setminus \{c_{v_1}\}$, then $Q t \subseteq L$ and $t|_L \in NP_L$, so by Lemma 1(1) there exists $r \in L$ with $(t|_L)^{n - 2} = c_r$. Then for every $x \in Q$, $x t \in L$, hence $x t^{n - 1} = (x t) t^{n - 2} = r$, so $t^{n - 1} = c_r$ and $t \in NP_Q$.

*(3)* We induct on $n \ge 1$. The case $n = 1$ is immediate, and for $n = 2$ every $t \in B_Q(\prec) = \{c_{v_1}, c_{v_2}\}$ is already constant. For $n \ge 3$, let $t_1, t_2, \dots, t_{n-1} \in B_Q(\prec)$. If $t_m = c_{v_1}$ for some $1 \le m \le n - 1$, then $t_1 \cdots t_m = c_{v_1}$, so $t_1 \cdots t_{n-1} = c_{v_1}(t_{m+1} \cdots t_{n-1})$ is constant. Otherwise $t_1, \dots, t_{n-1} \in B_Q(\prec) \setminus \{c_{v_1}\}$, so $Q t_1 \subseteq L$ and $t_2|_L, \dots, t_{n-1}|_L \in B_L(\prec|_L)$. By the induction hypothesis, $(t_2 \cdots t_{n-1})|_L = (t_2|_L)\cdots(t_{n-1}|_L)$ is constant on $L$. Since $Q t_1 \subseteq L$, $t_1(t_2 \cdots t_{n-1})$ is constant on $Q$. $\square$

---

### Theorem 1 (Exact Upper Bound and Uniqueness of $B_n$)
Let $Q$ be a finite set of cardinality $n \ge 1$, and let $S \subseteq NP_Q$ be a subsemigroup of $T_Q$. Then
$$|S| \le b_n,$$
with equality $|S| = b_n$ if and only if $S = B_Q(\prec)$ for some total ordering $\prec$ of $Q$ (equivalently, when $Q = [n]$, $S$ is conjugate to $B_n$ in $S_n$).

**Proof.**
By Lemma 5(2), $B_Q(\prec)$ is a subsemigroup of $NP_Q$ of cardinality $b_n$, so sufficiency in the equality condition holds. We prove $|S| \le b_n$ and necessity of the equality condition by strong induction on $n \ge 1$.

*Base cases:*
- For $n = 1$, $Q = \{v_1\}$ and $NP_Q = \{c_{v_1}\} = B_Q(\prec)$ has size $1 = b_1$, so $|S| \le 1$ with equality iff $S = B_Q(\prec)$.
- For $n = 2$, $Q = \{v_1, v_2\}$ and by Lemma 1(1), $NP_Q = \{c_{v_1}, c_{v_2}\} = B_Q(v_1 \prec v_2)$ has size $2 = b_2$, so $|S| \le 2$ with equality iff $S = B_Q(v_1 \prec v_2)$.

*Inductive step ($n \ge 3$):* Assume the theorem holds for all sets of cardinality strictly less than $n$, and let $S \subseteq NP_Q$ be a subsemigroup. By Lemma 3, there exist a bipartition $Q = L \sqcup R$ with
$$a := |L| \ge 2, \qquad b := |R| \ge 1, \qquad a + b = n,$$
and two distinct elements $u_0, v_0 \in L$ such that:
1. every $f \in S$ satisfies either $Q f \subseteq L$ or $Q f \subseteq R$;
2. every $f \in S$ satisfies $u_0 f = v_0 f$.

Because $Q \neq \emptyset$ and $L \cap R = \emptyset$, property (1) partitions $S$ into two disjoint subsets:
$$S_L := \{f \in S : Q f \subseteq L\}, \qquad S_R := \{f \in S : Q f \subseteq R\}, \qquad |S| = |S_L| + |S_R|.$$

**Bounding $|S_L|$:** If $S_L = \emptyset$, then $|S_L| = 0 < a^b b_a$. Suppose $S_L \neq \emptyset$. For any $f, g \in S_L$, we have $Q(fg) = (Q f) g \subseteq L g \subseteq Q g \subseteq L$, so $S_L$ is a subsemigroup of $S$. Because every $f \in S_L$ satisfies $L f \subseteq L$, the restriction map $\rho_L : S_L \to T_L$, $f \mapsto f|_L$, is a semigroup homomorphism: for $x \in L$, $x f \in L$, so $x((fg)|_L) = (x f) g = x((f|_L)(g|_L))$. Hence $\rho_L(S_L)$ is a subsemigroup of $T_L$. Moreover, $\rho_L(S_L) \subseteq NP_L$: if $f|_L$ permuted a subset $X \subseteq L$ with $|X| \ge 2$, then $f$ would permute $X \subseteq Q$, contradicting $f \in NP_Q$. Since $|L| = a < n$, the induction hypothesis gives
$$|\rho_L(S_L)| \le b_a.$$
Each $f \in S_L$ is uniquely determined by the pair $(f|_L, f|_R) \in \rho_L(S_L) \times L^R$ (since $Q f \subseteq L$ implies $R f \subseteq L$). Thus
$$|S_L| \le |L|^{|R|}\, |\rho_L(S_L)| = a^b |\rho_L(S_L)| \le a^b b_a.$$

**Bounding $|S_R|$:** If $S_R = \emptyset$, then $|S_R| = 0 < b^{a - 1} b_b$. Suppose $S_R \neq \emptyset$. By the exact same reasoning, $S_R$ is a subsemigroup of $S$ and the restriction map $\rho_R : S_R \to T_R$, $f \mapsto f|_R$, maps $S_R$ onto a subsemigroup $\rho_R(S_R) \subseteq NP_R$. Since $|R| = b < n$, the induction hypothesis gives
$$|\rho_R(S_R)| \le b_b.$$
Each $f \in S_R$ is uniquely determined by $(f|_R, f|_L) \in \rho_R(S_R) \times R^L$. Crucially, by property (2), every $f \in S_R$ satisfies $u_0 f = v_0 f$ where $u_0, v_0 \in L$ are distinct; hence $f|_L$ is uniquely determined by its restriction to $L \setminus \{v_0\}$ (a set of size $a - 1$), leaving at most $|R|^{a - 1} = b^{a - 1}$ choices for $f|_L$. Thus
$$|S_R| \le b^{a - 1} |\rho_R(S_R)| \le b^{a - 1} b_b.$$

Adding the two bounds gives
$$|S| = |S_L| + |S_R| \le a^b |\rho_L(S_L)| + b^{a - 1} |\rho_R(S_R)| \le a^b b_a + b^{a - 1} b_b.$$

We now consider the two cases for $b \ge 1$:
- **Case 1: $b \ge 2$.** Since $a \ge 2$ and $b \ge 2$, Lemma 4(3) yields the strict inequality
  $$|S| \le a^b b_a + b^{a - 1} b_b < b_{a + b} = b_n.$$
  In particular, $|S| = b_n$ cannot hold in this case.
- **Case 2: $b = 1$.** Then $a = n - 1$, $R = \{v_1\}$ for a unique element $v_1 \in Q$, $L = Q \setminus \{v_1\}$, $b_1 = 1$, and $1^{a - 1} = 1$. Thus
  $$|S| = |S_L| + |S_R| \le (n - 1)|\rho_L(S_L)| + 1 \le (n - 1) b_{n - 1} + 1 = b_n.$$

This proves $|S| \le b_n$ in all cases.

Finally, suppose equality $|S| = b_n$ holds. By Case 1, we must have $b = 1$, so $R = \{v_1\}$ and $L = Q \setminus \{v_1\}$. Every inequality in Case 2 must be an equality:
1. $|S_R| = 1$: since $S_R \subseteq \{f \in T_Q : Q f \subseteq \{v_1\}\} = \{c_{v_1}\}$, we have $S_R = \{c_{v_1}\}$.
2. $|\rho_L(S_L)| = b_{n - 1}$: since $\rho_L(S_L)$ is a nonempty subsemigroup of $NP_L$ on the $(n - 1)$-element set $L$, the induction hypothesis gives a total ordering $v_2 \prec v_3 \prec \dots \prec v_n$ of $L$ such that $\rho_L(S_L) = B_L(\prec|_L)$.
3. $|S_L| = (n - 1)|\rho_L(S_L)|$: since every $f \in S_L$ is uniquely determined by the pair $(v_1 f, f|_L) \in L \times \rho_L(S_L)$, which has cardinality $(n - 1)|\rho_L(S_L)|$, every such pair must occur in $S_L$; thus
   $$S_L = \bigl\{ f \in T_Q : v_1 f \in L \text{ and } f|_L \in B_L(\prec|_L) \bigr\}.$$

Extending $\prec|_L$ to the total ordering $v_1 \prec v_2 \prec \dots \prec v_n$ on $Q$, Lemma 5(1) yields
$$S = S_R \sqcup S_L = \{c_{v_1}\} \sqcup \bigl\{ f \in T_Q : v_1 f \in L \text{ and } f|_L \in B_L(\prec|_L) \bigr\} = B_Q(\prec). \quad \square$$

---

## 5. Minimum Generating Set of $B_n$ and Full Settlement of the Conjecture

For $n \ge 3$, define (following Brzozowski–Liu, `Syn_Definite_revised.tex`, `L409–415`):
$$C_n := \bigl\{ t \in B_n : m t \le n - 1 \text{ for all } m \in [n] \bigr\},$$
$$\alpha : C_n \to B_n, \qquad m\,\alpha(t) := m t + 1 \quad (m \in [n]),$$
$$H_n := B_n \setminus \alpha(C_n).$$

### Theorem 2 (Exact Minimum Generating Set of $B_n$)
1. For $n = 2$, $B_2 = \{c_1, c_2\}$ has unique minimum generating set $B_2$, of size $2$.
2. For every $n \ge 3$:
   - **(a)** $\alpha$ maps $C_n$ injectively into $B_n$, with $|\alpha(C_n)| = |C_n| = b_{n - 1} = \lfloor e \cdot (n - 2)! \rfloor$.
   - **(b)** $H_n$ is the unique minimum generating set of $B_n$: that is, $\langle H_n \rangle = B_n$, and every generating set $G \subseteq B_n$ satisfies $H_n \subseteq G$.
   - **(c)** $|H_n| = b_n - b_{n - 1} = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$.

**Proof.**
*(1)* In $B_2 = \{c_1, c_2\}$, we have $c_1^m = c_1$ and $c_2^m = c_2$ for all $m \ge 1$. Thus neither $\{c_1\}$ nor $\{c_2\}$ generates $B_2$, so $B_2$ itself is the unique minimum generating set, of size $2$.

*(2)(a)* Let $t \in B_{n, k} \cap C_n$. We cannot have $k = n$, since $t \in B_{n, n}$ implies $n t = n$, contradicting $t \in C_n$. Hence $1 \le k \le n - 1$. We verify $\alpha(t) \in B_{n, k + 1}$:
- For $1 \le m < k$: $m t > m$ and $m t \le n - 1$, so $m < m + 1 < m t + 1 = m\,\alpha(t) \le n$.
- For $m = k$: $k t = k$, so $k\,\alpha(t) = k + 1 > k$.
- For $k + 1 \le m \le n$: $m > k$, so $m t = k$ and $m\,\alpha(t) = k + 1$.
Thus $\alpha(t) \in B_{n, k + 1} \subseteq B_n$, so $\alpha : C_n \to B_n$ is well-defined. Clearly $\alpha(t_1) = \alpha(t_2) \implies m t_1 + 1 = m t_2 + 1\;\forall m \implies t_1 = t_2$, so $\alpha$ is injective.

To count $|C_n|$, fix $1 \le k \le n - 1$. A transformation $t \in B_{n, k} \cap C_n$ is specified by fixing $m t = k$ for all $m \ge k$ (which already satisfies $k \le n - 1$) and independently choosing $m t \in \{m + 1, \dots, n - 1\}$ ($n - 1 - m$ choices) for each $1 \le m < k$. Hence
$$|B_{n, k} \cap C_n| = \prod_{m=1}^{k-1} (n - 1 - m) = \frac{(n - 2)!}{(n - 1 - k)!}.$$
Summing over $k = 1, \dots, n - 1$ and setting $j := n - 1 - k$ (which runs from $n - 2$ down to $0$), Lemma 4(1) (applicable since $n - 1 \ge 2$) gives
$$|\alpha(C_n)| = |C_n| = \sum_{k=1}^{n-1} \frac{(n - 2)!}{(n - 1 - k)!} = \sum_{j=0}^{n-2} \frac{(n - 2)!}{j!} = b_{n - 1} = \lfloor e \cdot (n - 2)! \rfloor.$$

*(2)(b)* We first prove that $B_n \cdot B_n \subseteq \alpha(C_n) \cup \{c_1\}$, $c_1 \notin \alpha(C_n)$, and $(B_n \setminus \{c_1\}) \cdot (B_n \setminus \{c_1\}) \subseteq B_n \setminus \{c_1\}$.

Since every $t \in \alpha(C_n)$ satisfies $m t \ge 2$ for all $m \in [n]$ while $1 c_1 = 1$, we have $c_1 \notin \alpha(C_n)$. Now take arbitrary $t_1 \in B_{n, i}$ and $t_2 \in B_{n, j}$ ($1 \le i, j \le n$):
- **Subcase $j = 1$:** Here $t_2 = c_1$, so $t_1 t_2 = c_1 \in \{c_1\}$.
- **Subcase $2 \le j \le i \le n$:** Define $t_0(m) := m t_1 t_2 - 1$ for $m \in [n]$. We verify $t_0 \in B_{n, j - 1} \cap C_n$:
  - If $m \ge j - 1$: when $m \ge i$, $m t_1 = i \ge j$; when $j - 1 \le m < i$, $m t_1 \ge m + 1 \ge j$. In both cases $m t_1 \ge j$, so $(m t_1) t_2 = j$, giving $m t_0 = j - 1 \in \{1, \dots, n - 1\}$.
  - If $1 \le m < j - 1$: since $m < j - 1 < i$, we have $m t_1 \ge m + 1$. If $m t_1 \ge j$, then $(m t_1) t_2 = j \ge m + 2$; if $m t_1 < j$, then $(m t_1) t_2 \ge m t_1 + 1 \ge m + 2$. Thus $m + 2 \le (m t_1) t_2 \le n$, so $m < m + 1 \le m t_0 \le n - 1$.
  Hence $t_0 \in B_{n, j - 1} \cap C_n$ and $t_1 t_2 = \alpha(t_0) \in \alpha(C_n)$.
- **Subcase $1 \le i < j \le n$:** Set $r := i t_2$. Since $i < j$ and $t_2 \in B_{n, j}$, we have $i < r \le n$, so $1 \le i \le r - 1 \le n - 1$. Define $t_0(m) := m t_1 t_2 - 1$. We verify $t_0 \in B_{n, r - 1} \cap C_n$:
  - If $m \ge r - 1$: since $r - 1 \ge i$, we have $m \ge i$, so $m t_1 = i$ and $(m t_1) t_2 = i t_2 = r$, giving $m t_0 = r - 1 \in \{1, \dots, n - 1\}$.
  - If $i \le m < r - 1$: still $m \ge i$, so $m t_1 = i$ and $(m t_1) t_2 = r$, giving $m t_0 = r - 1$, which satisfies $m < r - 1 \le n - 1$.
  - If $1 \le m < i$: since $m < i < j$, we have $m t_1 \ge m + 1$. If $m t_1 \ge j$, then $(m t_1) t_2 = j \ge m + 2$; if $m t_1 < j$, then $(m t_1) t_2 \ge m t_1 + 1 \ge m + 2$. Thus $m + 2 \le (m t_1) t_2 \le n$, so $m < m + 1 \le m t_0 \le n - 1$.
  Hence $t_0 \in B_{n, r - 1} \cap C_n$ and $t_1 t_2 = \alpha(t_0) \in \alpha(C_n)$.

In all subcases, $t_1 t_2 \in \alpha(C_n) \cup \{c_1\}$, and whenever $t_2 \neq c_1$ (i.e., $j \ge 2$) we have $t_1 t_2 \in \alpha(C_n) \subseteq B_n \setminus \{c_1\}$; in particular $B_n \setminus \{c_1\}$ is closed under composition.

Now let $G \subseteq B_n$ be any generating set of $B_n$ ($\langle G \rangle = B_n$):
- Every $h \in H_n \setminus \{c_1\}$ does not lie in $\alpha(C_n) \cup \{c_1\} \supseteq B_n \cdot B_n$, so $h$ cannot be written as any product of two or more elements of $B_n$; hence $h \in G$.
- Since $B_n \setminus \{c_1\}$ is closed under composition and does not contain $c_1$, no product of elements of $B_n \setminus \{c_1\}$ can equal $c_1$; hence $c_1 \in G$.
Therefore $H_n \subseteq G$.

Conversely, we prove $\langle H_n \rangle = B_n$. Consider the shift transformation $s := [2, 3, \dots, n, n] \in B_{n, n}$ (i.e., $m s = \min(m + 1, n)$). We claim $s \in H_n$: if $s = \alpha(t_0)$ for some $t_0 \in C_n$, then $1 t_0 = 1 s - 1 = 1$, forcing $t_0 \in B_{n, 1} = \{c_1\}$ (since every $t \in B_{n, k}$ with $k \ge 2$ satisfies $1 t > 1$), which would imply $2 s = 2 t_0 + 1 = 2$, contradicting $2 s = 3$ (here we use $n \ge 3$). Hence $s \in B_n \setminus \alpha(C_n) = H_n$.

We now prove by strong induction on $\Sigma(t) := \sum_{m=1}^n (m t)$ that every $t \in B_n$ belongs to $\langle H_n \rangle$. If $t \in H_n$, this is immediate. Otherwise $t \in \alpha(C_n)$, so $t = \alpha(t_0)$ for some $t_0 \in C_n$. Because $m t_0 \in \{1, \dots, n - 1\}$ for all $m \in [n]$, we have
$$m(t_0 s) = (m t_0) s = m t_0 + 1 = m\,\alpha(t_0) = m t \qquad \text{for all } m \in [n],$$
so $t = t_0 s$. Since $\Sigma(t_0) = \Sigma(t) - n < \Sigma(t)$, the induction hypothesis gives $t_0 \in \langle H_n \rangle$, and since $s \in H_n$, we conclude $t = t_0 s \in \langle H_n \rangle$. Thus $\langle H_n \rangle = B_n$.

*(2)(c)* Since $\alpha(C_n) \subseteq B_n$, part (2)(a) and Lemma 4(1) give
$$|H_n| = |B_n| - |\alpha(C_n)| = b_n - b_{n - 1} = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor. \quad \square$$

---

### Corollary 1 (Settlement of the Brzozowski–Liu Conjecture)
Let $L \subseteq \Sigma^*$ be a definite language with state complexity $n > 1$. Then:
1. $\sigma(L) \le \lfloor e \cdot (n - 1)! \rfloor$.
2. If $\sigma(L) = \lfloor e \cdot (n - 1)! \rfloor$, then $|\Sigma| \ge \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ (more sharply, $|\Sigma| \ge \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ for all $n \ge 3$, and $|\Sigma| \ge 2$ for $n = 2$).
3. The bound $\sigma(L) = \lfloor e \cdot (n - 1)! \rfloor$ is attained for every $n > 1$, with alphabet size $|\Sigma| = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ for every $n \ge 3$ and $|\Sigma| = 2$ for $n = 2$.

**Proof.**
Let $\mathcal{D} = (Q, \Sigma, \delta, q_1, F_{\mathcal{D}})$ be the minimal DFA of $L$, so $|Q| = n > 1$.

*(1)* By Lemma 1(2), $T_L$ is a subsemigroup of $NP_Q$ with $\sigma(L) = |T_L|$. By Theorem 1 and Lemma 4(1),
$$\sigma(L) = |T_L| \le b_n = \lfloor e \cdot (n - 1)! \rfloor.$$

*(2)* Assume $\sigma(L) = |T_L| = \lfloor e \cdot (n - 1)! \rfloor = b_n$. By Theorem 1, $T_L = B_Q(\prec)$ for some total ordering $\prec$ of $Q$, so $T_L \cong B_n$. By Lemma 1(2), $G := \{t_a : a \in \Sigma\}$ is a generating set of $T_L \cong B_n$, and $|\Sigma| \ge |G|$.
- If $n \ge 3$, Theorem 2(2) yields $|\Sigma| \ge |G| \ge |H_n| = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$.
- If $n = 2$, Theorem 2(1) yields $|\Sigma| \ge |G| \ge 2 > 0 = 2 - 2 = \lfloor e \cdot 1! \rfloor - \lfloor e \cdot 0! \rfloor$.
Hence $|\Sigma| \ge \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ holds for every $n > 1$.

*(3)* For $n = 2$, take $\Sigma = \{a, b\}$ and $L = \{a, b\}^* b$ (definite with $E = \emptyset$, $F = \{b\}$). Its minimal DFA has $2$ states $Q = \{1, 2\}$, initial state $1$, final state $\{2\}$, and transitions $t_a = c_1$, $t_b = c_2$, giving $T_L = \{c_1, c_2\} = B_2$, $\sigma(L) = 2 = \lfloor e \cdot 1! \rfloor$, and $|\Sigma| = 2$.

For $n \ge 3$, define the DFA $\mathcal{D}_n := ([n], H_n, \delta, 1, \{n\})$ with $\delta(m, h) := m h$ for $m \in [n], h \in H_n$. By Theorem 2(2), its transition semigroup is $\langle H_n \rangle = B_n$, of size $b_n = \lfloor e \cdot (n - 1)! \rfloor$, and its alphabet has size $|H_n| = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$.
- **Minimality:** Every state $k \in [n]$ is reached from $1$ by the constant transformation $c_k \in B_{n, k} \subseteq B_n$. State $n$ is distinguished from every $i < n$ by the empty word $\varepsilon$ since $F_{\mathcal{D}_n} = \{n\}$. For any $1 \le i < j < n$, define $t \in T_{[n]}$ by $m t := m + 1$ for $1 \le m \le i$ and $m t := n$ for $i < m \le n$; then $m t > m$ for all $1 \le m < n$ and $n t = n$, so $t \in B_{n, n} \subseteq B_n$, while $i t = i + 1 < n$ (since $i \le n - 2$) and $j t = n$, distinguishing $i$ and $j$. Thus $\mathcal{D}_n$ is minimal and $L(\mathcal{D}_n)$ has state complexity $n$.
- **Definiteness:** By Lemma 5(3), every word $v \in H_n^{n-1}$ induces a constant transformation $t_v = c_{q_v}$ on $[n]$. Hence for every $u \in H_n^*$ and $v \in H_n^{n-1}$, $\delta(1, u v) = q_v$ depends solely on the suffix $v$. Therefore
  $$L(\mathcal{D}_n) = \bigl\{w \in H_n^* : |w| < n - 1,\; \delta(1, w) = n\bigr\} \;\cup\; H_n^*\bigl\{v \in H_n^{n-1} : q_v = n\bigr\},$$
  which is of the form $E \cup H_n^* F$ with finite $E, F$, so $L(\mathcal{D}_n)$ is definite. $\square$

---

### Remark 5.1 (Boundary Nuance at $n = 2$)
In Brzozowski–Liu (`Syn_Definite_revised.tex`, Theorem at `L414–437` and Corollary at `L443`), the formula $|H_n| = \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ was stated for all $n > 1$, overlooking the $n = 2$ boundary case where $\sum_{j=0}^{0} \frac{0!}{j!} = 1 \neq 2 = \lfloor e \cdot 0! \rfloor$, $H_2 = B_2 \setminus \alpha(C_2) = \{c_1\}$ fails to generate $B_2 = \{c_1, c_2\}$ (because $[2, \dots, n, n] = [2, 2] \in \alpha(C_2)$ when $n = 2$), and $\lfloor e \cdot 1! \rfloor - \lfloor e \cdot 0! \rfloor = 2 - 2 = 0$ cannot be achieved as an alphabet size for a $2$-state DFA with $\sigma(L) = 2$. As proved in Theorem 2 and Corollary 1 above, the Conjecture itself (`L450–451`) holds as an inequality for **all** $n > 1$ (since $|\Sigma| \ge 2 > 0$ at $n = 2$), while the exact minimum alphabet size achieving $\sigma(L) = \lfloor e \cdot (n - 1)! \rfloor$ is $2$ for $n = 2$ and $\lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$ for every $n \ge 3$.

### Corollary 2 (Generalized Definite Languages)
By Iván and Nagy-György (*Acta Cybernetica* **22**(3):687–701, 2016 / `arXiv:1402.7289`, Section "Syntactic complexity"), the maximum syntactic semigroup size of a generalized definite language of state complexity $n$ coincides with that of definite languages of state complexity $n$. Combined with Corollary 1, the exact syntactic complexity of generalized definite languages with state complexity $n > 1$ is $\lfloor e \cdot (n - 1)! \rfloor$.

---

## 6. Independent Computational Verification

The companion pure-Python script [`verify.py`](verify.py) (zero floating point, zero true division, zero randomness, verified by AST self-audit) independently checks:
1. Exact integer arithmetic for $b_n$, the floor identity $b_n = \lfloor e \cdot (n - 1)! \rfloor$, and Lemma 4 across all $2 \le a, b \le 25$ (including every intermediate case bound).
2. Lemma 1 characterization of $NP_n$ exhaustively over all $n^n$ transformations in $T_n$ for $n = 1, 2, 3, 4$.
3. Exhaustive verification of Lemmas 2–3 and Theorem 1 over all closed subsemigroups of $NP_n$ for $n = 2, 3$ and via exact sink-pair branch-and-bound over all closed subsemigroups of $NP_4$, plus all maximal timestamped merge-tree semigroups for $n = 3, 4, 5, 6$.
4. Explicit construction of $B_n$, $C_n$, $\alpha(C_n)$, $H_n$, full pairwise multiplication table verification of Theorem 2, minimality of $\mathcal{D}_n$, and exact verification that $B_n^{n-1}$ consists solely of constant maps for $n = 2, 3, 4, 5, 6$.
