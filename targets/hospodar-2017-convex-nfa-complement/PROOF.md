# Proof: No $n$-State Prefix- and Suffix-Convex Language Meets $2^n$ for Nondeterministic Complementation ($n \ge 3$)

**Target:** Conjecture of M. Hospodár, G. Jirásková, and P. Mlynárčik, *"Nondeterministic complexity in subclasses of convex languages"*, *Theoretical Computer Science* 787 (2019), 89–110 (`doi:10.1016/j.tcs.2018.12.027`; preliminary version *CIAA 2017*, LNCS 10329, pp. 138–150), p. 20:
> *"The exact complexity of complementation in these two classes [factor- and subword-convex] remains open, and we conjecture that the upper bound $2^n$ cannot be met by any factor-convex language."*

---

## 1. Preliminaries

Let $\Sigma$ be a finite alphabet, and let $L \subseteq \Sigma^*$. Throughout, an **NFA** has a single initial state (matching HM19 §2): $N = (Q, \Sigma, \delta, s, F)$ with $|Q| = n$, $s \in Q$, $F \subseteq Q$, and transition map $\delta : Q \times \Sigma \to 2^Q$. We write $q \cdot a := \delta(q, a)$ and extend to subsets $S \subseteq Q$ and words $w \in \Sigma^*$ by $S \cdot a := \bigcup_{q \in S} (q \cdot a)$, $S \cdot \varepsilon := S$, and $S \cdot (wa) := (S \cdot w) \cdot a$. Let $L(N_S) := \{v \in \Sigma^* : (S \cdot v) \cap F \ne \emptyset\}$ be the language accepted from state subset $S$. The **subset automaton** $\mathcal{D}(N)$ has state set $2^Q$, initial state $\{s\}$, accepting states $\{S \subseteq Q : S \cap F \ne \emptyset\}$, and transitions $S \mapsto S \cdot a$.

The **reversed NFA** is $N^R = (Q, \Sigma, \delta_R, F, \{s\})$ (with multiple initial states $F$ and single accepting state $s$), where $q \cdot_R a := \{p \in Q : q \in p \cdot a\}$. It accepts $L^R = \{w^R : w \in L\}$. For $T \subseteq Q$, write $L(N^R_T) := \{v \in \Sigma^* : s \in T \cdot_R v\}$. Its subset automaton $\mathcal{D}(N^R)$ has state set $2^Q$, initial state $F$, accepting states $\{T \subseteq Q : s \in T\}$, and transitions $T \mapsto T \cdot_R a$.

A language $L \subseteq \Sigma^*$ is:
- **prefix-convex** if whenever $u, uxy \in L$ ($u, x, y \in \Sigma^*$), we have $ux \in L$;
- **suffix-convex** if whenever $y, xuy \in L$ ($x, u, y \in \Sigma^*$), we have $uy \in L$ (equivalently, $L^R$ is prefix-convex);
- **factor-convex** if whenever $u, w \in L$ with $u$ a factor of $v$ and $v$ a factor of $w$, we have $v \in L$;
- **subword-convex** if whenever $u, w \in L$ with $u$ a subsequence of $v$ and $v$ a subsequence of $w$, we have $v \in L$.

Clearly every subword-convex language is factor-convex, and every factor-convex language is both prefix-convex and suffix-convex.

For any regular language $K \subseteq \Sigma^*$, $\mathrm{sc}(K)$ denotes the number of states in the minimal complete DFA accepting $K$, and $\mathrm{nsc}(K)$ denotes the number of states in the minimal single-initial-state NFA accepting $K$. Note $\mathrm{nsc}(K) \le \mathrm{sc}(K)$, and $\mathrm{sc}(K^c) = \mathrm{sc}(K)$.

---

## 2. Main Theorem

**Theorem 1.** *Let $n \ge 3$ be an integer, let $\Sigma$ be any finite alphabet, and let $L \subseteq \Sigma^*$ be a language that is both prefix-convex and suffix-convex (in particular, any factor-convex or subword-convex language). If $L$ is accepted by an $n$-state NFA, then*
$$\mathrm{nsc}(L^c) \le 2^n - 1.$$

*Proof.* Let $N = (Q, \Sigma, \delta, s, F)$ be an $n$-state NFA accepting $L$. Assume for the sake of contradiction that $\mathrm{nsc}(L^c) = 2^n$. (If $|\Sigma| = 0$, then $|\Sigma^*| = 1$ and $\mathrm{nsc}(L^c) \le 1 < 2^n$, so assume $|\Sigma| \ge 1$.)

### Step 0: $F \ne \emptyset$ and $s \notin F$.

If $F = \emptyset$, then $L = \emptyset$ and $L^c = \Sigma^*$, so $\mathrm{nsc}(L^c) = 1 < 2^n$, contradiction.

Suppose $s \in F$. Then $\varepsilon \in L$. Since $L$ is suffix-convex, for every $uv \in L$ ($u, v \in \Sigma^*$), $\varepsilon$ is a suffix of $v$ and $v$ is a suffix of $uv$, so $v \in L$; hence $L$ is suffix-closed. Now consider any reachable state $S \subseteq Q$ in $\mathcal{D}(N)$ with $s \in S$, say $S = \{s\} \cdot u$. For any $v \in \Sigma^*$, if $v \in L$ then $v \in L(N_{\{s\}}) \subseteq L(N_S)$; conversely, if $v \in L(N_S)$ then $uv \in L$, so $v \in L$ by suffix-closure. Thus $L(N_S) = L = L(N_{\{s\}})$ for every reachable subset $S$ containing $s$. All reachable subsets containing $s$ are therefore equivalent in $\mathcal{D}(N)^c$ (the complement of $\mathcal{D}(N)$, which accepts $L^c$), leaving at most $2^{n-1} + 1$ inequivalent reachable states (the subsets of $Q \setminus \{s\}$, plus $\{s\}$). Hence $\mathrm{nsc}(L^c) \le \mathrm{sc}(L^c) \le 2^{n-1} + 1 < 2^n$ (as $n \ge 3$), contradiction.

Therefore $F \ne \emptyset$ and $s \notin F$.

### Step 1: Structure of $\mathcal{D}(N)$ and Lemma 1.

Since $2^n = \mathrm{nsc}(L^c) \le \mathrm{sc}(L^c) = \mathrm{sc}(L) \le 2^n$, the subset automaton $\mathcal{D}(N)$ is minimal:
- **(F1)** Every subset $S \subseteq Q$ is reachable from $\{s\}$ in $\mathcal{D}(N)$.
- **(F2)** All $2^n$ subsets in $2^Q$ are pairwise distinguishable in $\mathcal{D}(N)$; in particular, $L(N_T) \ne \emptyset$ for every non-empty $T \subseteq Q$ (since $T \not\equiv \emptyset$).

**Lemma 1.** *Every letter $a \in \Sigma$ satisfies at least one of the following:*
- **(A)** *For every $q \in Q$, either $q \cdot a = \emptyset$ or $(q \cdot a) \cap F \ne \emptyset$.*
- **(B)** *For every $f \in F$, we have $(f \cdot a) \cap F \ne \emptyset$.*

*Proof of Lemma 1.* Suppose (B) fails for $a$: there exists $f \in F$ with $(f \cdot a) \cap F = \emptyset$. Let $q \in Q$ be arbitrary, and put $S := \{f, q\}$ (if $q = f$, then $S = \{f\}$). By (F1), there exists $u \in \Sigma^*$ with $\{s\} \cdot u = S$. Since $f \in S \cap F$, we have $u \in L$. If $S \cdot a = \emptyset$, then $q \cdot a = \emptyset$. Otherwise $S \cdot a \ne \emptyset$, so by (F2) there exists $v \in L(N_{S \cdot a})$, whence $uav \in L$. Since $u \in L$ and $uav \in L$, prefix-convexity of $L$ implies $ua \in L$, i.e., $(S \cdot a) \cap F \ne \emptyset$. Because $(f \cdot a) \cap F = \emptyset$ and $S \cdot a = (f \cdot a) \cup (q \cdot a)$, we conclude $(q \cdot a) \cap F \ne \emptyset$. Thus (A) holds. $\square$

### Step 2: Structure of $\mathcal{D}(N^R)$ and Lemma 2.

Let $D_R = (P, \Sigma, \delta_{D_R}, d_0, F_R)$ be the minimal complete DFA accepting $(L^R)^c = (L^c)^R$, and let $r := |P| = \mathrm{sc}((L^c)^R)$. Construct a single-initial-state NFA $M = (P \sqcup \{q_{\mathrm{init}}\}, \Sigma, \delta_M, q_{\mathrm{init}}, F_M)$ (with $q_{\mathrm{init}} \notin P$) by setting:
- $F_M := \{d_0\}$ if $d_0 \notin F_R$, and $F_M := \{d_0, q_{\mathrm{init}}\}$ if $d_0 \in F_R$;
- $\delta_M(p, a) := \{p' \in P : \delta_{D_R}(p', a) = p\}$ for $p \in P$, $a \in \Sigma$;
- $\delta_M(q_{\mathrm{init}}, a) := \{p' \in P : \delta_{D_R}(p', a) \in F_R\}$ for $a \in \Sigma$.

Then $M$ accepts $L^c$: for $w = \varepsilon$, $\varepsilon \in L(M) \iff q_{\mathrm{init}} \in F_M \iff d_0 \in F_R \iff \varepsilon \in (L^R)^c \iff \varepsilon \in L^c$; for $w = a_1 a_2 \cdots a_\ell$ ($\ell \ge 1$), an accepting run $q_{\mathrm{init}} \xrightarrow{a_1} p_1 \xrightarrow{a_2} \cdots \xrightarrow{a_\ell} p_\ell$ has $p_\ell = d_0$ (as $p_\ell \in P \cap F_M$) and corresponds bijectively to $\delta_{D_R}(d_0, a_\ell \cdots a_2 a_1) \in F_R$, i.e., $w^R \in (L^R)^c$, i.e., $w \in L^c$.

Hence $2^n = \mathrm{nsc}(L^c) \le |P \sqcup \{q_{\mathrm{init}}\}| = r + 1$, giving $r \ge 2^n - 1$. Let $\mathcal{R}_R \subseteq 2^Q$ be the set of subsets reachable from $F$ in $\mathcal{D}(N^R)$. Because $D_R$ is the minimization of the complement of the reachable part of $\mathcal{D}(N^R)$, we have
$$|\mathcal{R}_R| \ge r \ge 2^n - 1, \quad \text{so} \quad |2^Q \setminus \mathcal{R}_R| \le 1.$$

Furthermore, $L(N^R_T) \ne \emptyset$ for every non-empty $T \subseteq Q$: picking any $u \in T$, by (F1) there exists $w \in \Sigma^*$ with $\{s\} \cdot w = \{u\}$, so $u \in \{s\} \cdot w$ implies $s \in \{u\} \cdot_R w^R \subseteq T \cdot_R w^R$, whence $w^R \in L(N^R_T)$.

**Lemma 2.** *Let $a \in \Sigma$.*
1. *There is no $W \in \mathcal{R}_R$ with $s \in W$ such that $W \cdot_R a \ne \emptyset$ and $s \notin W \cdot_R a$.*
2. *If $s \notin s \cdot_R a$ and there exists $q_0 \in Q \setminus \{s\}$ with $q_0 \cdot_R a \ne \emptyset$ and $s \notin q_0 \cdot_R a$, then for every $q \in Q \setminus \{s, q_0\}$ we have $s \in q \cdot_R a$ (equivalently, $Q \setminus \{s, q_0\} \subseteq s \cdot a$).*

*Proof of Lemma 2.*
1. Suppose $W \in \mathcal{R}_R$ has $s \in W$, $W \cdot_R a \ne \emptyset$, and $s \notin W \cdot_R a$. Write $W = F \cdot_R u$ for some $u \in \Sigma^*$. Since $s \in W$, we have $u \in L^R$. Since $W \cdot_R a \ne \emptyset$, there exists $v \in L(N^R_{W \cdot_R a})$, so $uav \in L^R$. Because $L^R$ is prefix-convex (as $L$ is suffix-convex), this gives $ua \in L^R$, i.e., $s \in F \cdot_R (ua) = W \cdot_R a$, contradiction.
2. Put $B_a := \{q \in Q \setminus \{s\} : s \notin q \cdot_R a\}$. Then $q_0 \in B_a$. For every subset $W \subseteq Q$ satisfying $\{s, q_0\} \subseteq W \subseteq \{s\} \cup B_a$, we have $s \in W$, $W \cdot_R a \supseteq q_0 \cdot_R a \ne \emptyset$, and $s \notin W \cdot_R a$ (since $s \notin s \cdot_R a$ and $s \notin q \cdot_R a$ for all $q \in B_a$). By part (1), no such $W$ lies in $\mathcal{R}_R$. There are exactly $2^{|B_a| - 1}$ such subsets $W$. Since $|2^Q \setminus \mathcal{R}_R| \le 1$, we obtain $2^{|B_a| - 1} \le 1$, so $|B_a| = 1$, i.e., $B_a = \{q_0\}$. Therefore every $q \in Q \setminus \{s, q_0\}$ satisfies $s \in q \cdot_R a$, which by definition of $\delta_R$ means $q \in s \cdot a$. $\square$

### Step 3: Case analysis on $|F|$.

Since $s \notin F$ and $F \ne \emptyset$, we have $1 \le |F| \le n - 1$. Put $M := Q \setminus (\{s\} \cup F)$, so $|M| = n - 1 - |F|$.

#### Case 1: $M \ne \emptyset$ (i.e., $1 \le |F| \le n - 2$).

Let $\mathcal{U} := \{T \subseteq M : T \ne \emptyset\}$. Since $M \ne \emptyset$, $\mathcal{U}$ is non-empty; also $\{s\} \notin \mathcal{U}$. By (F1), every subset in $\mathcal{U}$ is reachable from $\{s\}$ in $\mathcal{D}(N)$. Fix a shortest path in $\mathcal{D}(N)$ from $\{s\}$ to $\mathcal{U}$, and let its last transition be $S \cdot a = T$, where $S \notin \mathcal{U}$, $T \in \mathcal{U}$, and $a \in \Sigma$.

- Since $T \ne \emptyset$, we have $S \ne \emptyset$. Pick $u \in S$ with $u \cdot a \ne \emptyset$. Because $u \cdot a \subseteq T \subseteq M$ and $M \cap F = \emptyset$, we have $(u \cdot a) \cap F = \emptyset$. Thus $a$ fails (A), so by Lemma 1, $a$ satisfies **(B)**: $(f \cdot a) \cap F \ne \emptyset$ for all $f \in F$.
- Since $T \cap F = \emptyset$ and $a$ satisfies (B), we must have $S \cap F = \emptyset$.
- Because $S \ne \emptyset$, $S \cap F = \emptyset$, and $S \notin \mathcal{U}$ (so $S \not\subseteq M$), we must have **$s \in S$**.
- Therefore $s \cdot a \subseteq S \cdot a = T \subseteq M$, so **$(s \cdot a) \cap F = \emptyset$** and **$s \notin s \cdot a$** (equivalently, $s \notin s \cdot_R a$).
- Since $F \ne \emptyset$, pick any $f \in F$. By (B), there exists $f' \in F$ with $f' \in f \cdot a$, i.e., $f \in f' \cdot_R a$, so $f' \cdot_R a \ne \emptyset$. Moreover, $f' \notin s \cdot a$ implies $s \notin f' \cdot_R a$.
- Applying Lemma 2(2) to $a$ with $q_0 = f'$ yields **$Q \setminus \{s, f'\} \subseteq s \cdot a$** (and in particular, by the proof of Lemma 2(2) applied to $W = \{s, f'\}$, we also have **$\{s, f'\} \notin \mathcal{R}_R$**).

We split into two subcases:
- **Subcase 1a ($|F| \ge 2$):** Pick any $f'' \in F \setminus \{f'\}$. Since $s \notin F$, we have $f'' \in Q \setminus \{s, f'\} \subseteq s \cdot a$, contradicting $(s \cdot a) \cap F = \emptyset$.
- **Subcase 1b ($|F| = 1$, so $F = \{f'\}$):** Since $\{s, f'\} \notin \mathcal{R}_R$ and $|2^Q \setminus \mathcal{R}_R| \le 1$, we have $\mathcal{R}_R = 2^Q \setminus \{ \{s, f'\} \}$. Because $M \ne \emptyset$ and $M \ne \{s, f'\}$, the set $M$ lies in $\mathcal{U} \cap \mathcal{R}_R$. Also $F = \{f'\} \notin \mathcal{U}$. Take a shortest path in $\mathcal{D}(N^R)$ from $F$ to $\mathcal{U} \cap \mathcal{R}_R$, and let its last transition be $U \cdot_R b = T'$, where $U \in \mathcal{R}_R \setminus \mathcal{U}$, $T' \in \mathcal{U}$, and $b \in \Sigma$.
  - Since $T' \ne \emptyset$, we have $U \ne \emptyset$.
  - Because $U \in \mathcal{R}_R$, $U \cdot_R b = T' \ne \emptyset$, and $s \notin T'$, Lemma 2(1) implies **$s \notin U$**.
  - Since $U \ne \emptyset$, $s \notin U$, and $U \notin \mathcal{U}$, we must have $U \cap F \ne \emptyset$, hence **$f' \in U$** (as $F = \{f'\}$).
  - Therefore $f' \cdot_R b \subseteq U \cdot_R b = T' \subseteq M$. In particular, $s \notin f' \cdot_R b$ and $f' \notin f' \cdot_R b$, which mean **$f' \notin s \cdot b$** (i.e., $(s \cdot b) \cap F = \emptyset$) and **$f' \notin f' \cdot b$** (i.e., $(f' \cdot b) \cap F = \emptyset$).
  - Since $(f' \cdot b) \cap F = \emptyset$, $b$ fails (B), so by Lemma 1, $b$ satisfies **(A)**. Because $(s \cdot b) \cap F = \emptyset$, property (A) forces **$s \cdot b = \emptyset$**.
  - In particular, $s \notin s \cdot b$ (so $s \notin s \cdot_R b$). Since $U \cdot_R b = T' \ne \emptyset$, pick any $q_0 \in U$ with $q_0 \cdot_R b \ne \emptyset$. Since $s \notin U$ and $q_0 \cdot_R b \subseteq T' \subseteq M$, we have $q_0 \in Q \setminus \{s\}$ and $s \notin q_0 \cdot_R b$.
  - Applying Lemma 2(2) to $b$ with $q_0$ yields $Q \setminus \{s, q_0\} \subseteq s \cdot b = \emptyset$, contradicting $|Q \setminus \{s, q_0\}| = n - 2 \ge 1$ (since $n \ge 3$).

#### Case 2: $M = \emptyset$ (i.e., $F = Q \setminus \{s\}$ and $|F| = n - 1 \ge 2$).

Let $\mathcal{V} := \{T \subseteq F : 1 \le |T| \le |F| - 1\}$. Since $|F| = n - 1 \ge 2$, we have $|\mathcal{V}| = 2^{n-1} - 2 \ge 2$. Since $|2^Q \setminus \mathcal{R}_R| \le 1$, the intersection $\mathcal{V} \cap \mathcal{R}_R$ is non-empty. Also $F \notin \mathcal{V}$. Fix a shortest path in $\mathcal{D}(N^R)$ from $F$ to $\mathcal{V} \cap \mathcal{R}_R$, and let its last transition be $U \cdot_R b = T$, where $U \in \mathcal{R}_R \setminus \mathcal{V}$, $T \in \mathcal{V}$, and $b \in \Sigma$.

- Since $T \ne \emptyset$, we have $U \ne \emptyset$.
- Because $U \in \mathcal{R}_R$, $U \cdot_R b = T \ne \emptyset$, and $s \notin T$ (as $T \subseteq F$ and $s \notin F$), Lemma 2(1) implies **$s \notin U$**.
- Since $U \subseteq Q \setminus \{s\} = F$, $U \ne \emptyset$, and $U \notin \mathcal{V}$, we must have **$U = F$**, so $F \cdot_R b = T$.
- Since $|T| \le |F| - 1$, pick any $f_0 \in F \setminus T$. Then $f_0 \notin F \cdot_R b$, which means $(f_0 \cdot b) \cap F = \emptyset$. Thus $b$ fails (B), so by Lemma 1, $b$ satisfies **(A)**.
- Because $s \notin T = F \cdot_R b$, we have $(s \cdot b) \cap F = \emptyset$. By (A), this forces **$s \cdot b = \emptyset$** (in particular, $s \notin s \cdot_R b$).
- Because $F \cdot_R b = T \ne \emptyset$, pick any $q_0 \in F$ with $q_0 \cdot_R b \ne \emptyset$. Since $q_0 \cdot_R b \subseteq T \subseteq F$, we have $q_0 \in Q \setminus \{s\}$ and $s \notin q_0 \cdot_R b$.
- Applying Lemma 2(2) to $b$ with $q_0$ yields $Q \setminus \{s, q_0\} \subseteq s \cdot b = \emptyset$, contradicting $|Q \setminus \{s, q_0\}| = n - 2 \ge 1$ (since $n \ge 3$).

Both cases yield a contradiction. Hence $\mathrm{nsc}(L^c) \le 2^n - 1$. $\blacksquare$

---

## 3. Corollary, Sharpness at $n = 2$, and Improved Lower Bounds at $n = 3, 4$

**Corollary.** *For every $n \ge 3$ and every factor-convex (or subword-convex) regular language $L$ with $\mathrm{nsc}(L) = n$, we have $\mathrm{nsc}(L^c) \le 2^n - 1$. This settles the conjecture of Hospodár, Jirásková, and Mlynárčik (TCS 787 (2019), p. 20) in the affirmative.*

**Remark 1 (Sharpness at $n = 2$).** The hypothesis $n \ge 3$ is necessary. Over $\Sigma = \{a, b, c\}$, consider the 2-state NFA $N_2 = (\{0, 1\}, \{a, b, c\}, \delta, 0, \{1\})$ with
$$0 \cdot a = \{1\},\quad 1 \cdot a = \emptyset,\quad 0 \cdot b = 1 \cdot b = \emptyset,\quad 0 \cdot c = \{0, 1\},\quad 1 \cdot c = \{1\}.$$
Then $L(N_2) = c^+ \cup c^* a c^* = \{w \in \{a, c\}^+ : |w|_a \le 1\}$. If $u, w \in L(N_2)$ and $u$ is a subsequence of $v$ and $v$ is a subsequence of $w$, then $|v| \ge |u| \ge 1$, $|v|_b \le |w|_b = 0$, and $|v|_a \le |w|_a \le 1$, so $v \in L(N_2)$; hence $L(N_2)$ is **subword-convex** (and thus factor-convex). All four subsets of $\{0, 1\}$ are reachable and co-reachable: $\{0\} = 0 \cdot \varepsilon$, $\{1\} = 0 \cdot a$, $\{0, 1\} = 0 \cdot c$, $\emptyset = 0 \cdot b$, and $\{1\} = \{1\} \cdot_R \varepsilon$, $\{0\} = \{1\} \cdot_R a$, $\{0, 1\} = \{1\} \cdot_R c$, $\emptyset = \{1\} \cdot_R b$. Thus $\{(\varepsilon, \varepsilon), (a, a), (c, b), (b, c)\}$ is a fooling set of size $4$ for $L(N_2)^c$, giving $\mathrm{nsc}(L(N_2)^c) = 4 = 2^2$. (Notice why Case 1 and Case 2 fail at $n = 2$: $Q \setminus \{s, q_0\} = \emptyset$.)

**Remark 2 (Improved factor-convex lower bounds at $n = 3, 4$, strictly exceeding HM19's $2^{n-1} + 1$).**
- **$n = 3$, $|\Sigma| = 3$:** Let $N_3 = (\{0, 1, 2\}, \{a, b, c\}, \delta, 0, \{1\})$ with
  - $a$: $0 \mapsto \{0, 1, 2\}$, $1 \mapsto \emptyset$, $2 \mapsto \{1\}$;
  - $b$: $0 \mapsto \{0, 2\}$, $1 \mapsto \{1, 2\}$, $2 \mapsto \{1, 2\}$;
  - $c$: $0 \mapsto \{2\}$, $1 \mapsto \emptyset$, $2 \mapsto \{1, 2\}$.
  Then $L(N_3)$ is factor-convex (verified in `verify.py` via exact emptiness of $\mathrm{Fact}(L) \cap \Sigma^* L \Sigma^* \cap L^c$ and brute-force word checks), $\mathcal{D}(N_3)$ and $\mathcal{D}(N_3^R)$ each reach all $7$ subsets except $\{0, 1\}$, $\mathrm{sc}(L(N_3)^c) = 7 = 2^3 - 1$, and the 6 pairs of reachable subsets whose complements are co-reachable ($\{0\}, \{0,1,2\}, \{0,2\}, \{1,2\}, \{1\}, \emptyset$) form an explicit fooling set of size $6$, giving **$\mathrm{nsc}(L(N_3)^c) \ge 6 > 5 = 2^{3-1} + 1$**.
- **$n = 4$, $|\Sigma| = 5$:** Let $N_4 = (\{0, 1, 2, 3\}, \{a, b, c, d, e\}, \delta, 0, \{1\})$ with
  - $a$: $0 \mapsto \{0, 1, 2, 3\}$, $1 \mapsto \emptyset$, $2 \mapsto \{1, 3\}$, $3 \mapsto \{1\}$;
  - $b$: $0 \mapsto \{0, 2\}$, $1, 2, 3 \mapsto \{1, 2, 3\}$;
  - $c$: $0 \mapsto \{2, 3\}$, $1 \mapsto \emptyset$, $2, 3 \mapsto \{1, 2, 3\}$;
  - $d$: $0 \mapsto \{0, 2, 3\}$, $1 \mapsto \{1\}$, $2 \mapsto \{2\}$, $3 \mapsto \{0, 1, 3\}$;
  - $e$: $0 \mapsto \{0, 3\}$, $1 \mapsto \{1, 2\}$, $2 \mapsto \{1, 2\}$, $3 \mapsto \{0, 3\}$.
  Then $L(N_4)$ is factor-convex (verified exactly in `verify.py`), $\mathcal{D}(N_4)$ and $\mathcal{D}(N_4^R)$ each reach the exact same $12$ subsets (missing $\{0, 1\}, \{2\}, \{0, 1, 2\}, \{3\}$), $\mathrm{sc}(L(N_4)^c) = 11$, and the $10$ subsets whose complements are also co-reachable form an explicit fooling set of size $10$, giving **$\mathrm{nsc}(L(N_4)^c) \ge 10 > 9 = 2^{4-1} + 1$**.

*(Note on exact values: determining the exact maximum $\mathrm{nsc}(L^c)$ for factor-convex and subword-convex languages between $2^{n-1} + 1$ [resp. $6$ at $n = 3$, $10$ at $n = 4$] and $2^n - 1$ for all $n \ge 3$ remains open and is not claimed here.)*

---

## 4. Verification Summary

`verify.py` (pure integer, `0` floats, `0` `ast.Div`, run with `.venv/bin/python -B -W error -u`) independently verifies:
1. Exact factor-convexity (via emptiness of $\mathrm{Fact}(L) \cap \Sigma^* L \Sigma^* \cap L^c$ on the subset DFA), subword-convexity (for $N_2$), exact $\mathrm{sc}(L^c)$, exact reachable/co-reachable sets, and explicit word-pair fooling sets satisfying (F1) and (F2) for $N_2$ (size $4 = 2^2$), $N_3$ (size $6 > 5$), and $N_4$ (size $10 > 9$), plus independent brute-force word checks.
2. Reversal construction $M$ of size $r + 1$ verified exact against $L^c$ on random DFAs and all words up to length $7$.
3. Exhaustive check over all $512$ transition tables per letter on $n = 3$ (both $|F| = 1$ and $|F| = 2$) verifying Lemma 1, Lemma 2, and that no prefix- and suffix-convex $3$-state NFA achieves $\mathrm{nsc}(L^c) = 8$ (nor even $\min(\text{reach}, \text{rev\_reach}) = 7$ with $X_r = X_f^c$, nor $\max \text{both} > 6$).
4. Self-contained witness check confirming Case 1 and Case 2 fail only when $n - 2 = 0$ ($n = 2$), matching $N_2$.
