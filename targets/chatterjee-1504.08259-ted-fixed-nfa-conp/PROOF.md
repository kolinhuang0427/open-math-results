# Proof of $\mathrm{coNP}$-Hardness Refuting Chatterjee–Henzinger–Ibsen-Jensen–Otop (2017), Conjecture 3.9

**Target:** Conjecture 3.9 of Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, and Jan Otop, *"Edit Distance for Pushdown Automata"*, *Logical Methods in Computer Science* **13(3:23)** (2017), Section 3.3, p. 11 (see [TARGET.md](TARGET.md)).

**Label:** Written complexity-theoretic proof with exact pure-integer finite-instance verification ([verify.py](verify.py)); not peer-reviewed and not formalized in a proof assistant.

---

## 1. Main Theorems

We adhere strictly to the automata and edit-distance definitions in Chatterjee et al. (2017, Section 2.1, pp. 4–6):

- A PDA $\mathcal{A} = (\Sigma, \Gamma, Q, S, \delta, F)$ has finite transition relation $\delta \subseteq Q \times \Sigma \times (\Gamma \cup \{\perp\}) \times Q \times \Gamma^*$ (every transition consumes exactly one input letter; there are no $\epsilon$-transitions). The top of the stack is the rightmost symbol of the stack word: from $(q, \epsilon)$ on letter $a$ with $(q, a, \perp, q', u') \in \delta$ the next configuration is $(q', u')$; from $(q, u \gamma)$ ($\gamma \in \Gamma$) on letter $a$ with $(q, a, \gamma, q', u') \in \delta$ the next configuration is $(q', u u')$. Acceptance is by final state and empty stack: a run $\pi$ of length $k + 1$ on $w \in \Sigma^k$ is accepting iff $\pi[0] \in S \times \{\epsilon\}$ and $\pi[k] \in F \times \{\epsilon\}$.
- A DPDA is a PDA with $|S| = 1$ and total transition function $\delta : Q \times \Sigma \times (\Gamma \cup \{\perp\}) \to Q \times \Gamma^*$.
- An NFA is a PDA with empty stack alphabet ($\Gamma = \emptyset$); a DFA is a DPDA with $\Gamma = \emptyset$ (hence $|S| = 1$ and total $\delta : Q \times \Sigma \to Q$).
- For $w_1, w_2 \in \Sigma^*$, $ed(w_1, w_2)$ is the minimum number of single-letter insertions, deletions, and substitutions transforming $w_1$ into $w_2$, and $ed(\mathcal{L}_1, \mathcal{L}_2) = \sup_{w_1 \in \mathcal{L}_1} \inf_{w_2 \in \mathcal{L}_2} ed(w_1, w_2)$.

Recall the classical $\mathrm{NP}$-complete problem $\mathrm{Partition}$ (Karp 1972; Garey–Johnson 1979, `[SP12]`): given positive integers $c_1, \dots, c_m \in \mathbb{Z}_{> 0}$ ($m \geqslant 1$) encoded in binary, decide whether there exists a subset $I \subseteq \{1, \dots, m\}$ such that $\sum_{j \in I} c_j = \sum_{j \notin I} c_j$. Its complement $\overline{\mathrm{Partition}}$ is $\mathrm{coNP}$-complete.

Define two fixed complete DFAs (hence also NFAs):
1. $\mathcal{A}_{a^* b^*}$ over $\Sigma_2 := \{a, b\}$: $3$ states $\{q_0, q_1, q_{\mathrm{dead}}\}$, initial state $q_0$, accepting states $\{q_0, q_1\}$, transitions $(q_0, a) \mapsto q_0$, $(q_0, b) \mapsto q_1$, $(q_1, b) \mapsto q_1$, $(q_1, a) \mapsto q_{\mathrm{dead}}$, and $(q_{\mathrm{dead}}, \sigma) \mapsto q_{\mathrm{dead}}$ for $\sigma \in \Sigma_2$. Clearly $\mathcal{L}(\mathcal{A}_{a^* b^*}) = a^* b^*$. (Omitting $q_{\mathrm{dead}}$ gives an equivalent $2$-state NFA.)
2. $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ over $\Sigma_4 := \{0, 1, a, b\}$: $4$ states $\{q_0, q_1, q_2, q_{\mathrm{dead}}\}$, initial state $q_0$, accepting states $\{q_0, q_1, q_2\}$, transitions $(q_0, 0), (q_0, 1) \mapsto q_0$, $(q_0, a) \mapsto q_1$, $(q_0, b) \mapsto q_2$, $(q_1, a) \mapsto q_1$, $(q_1, b) \mapsto q_2$, $(q_2, b) \mapsto q_2$, and all remaining transitions to the sink $q_{\mathrm{dead}}$. Clearly $\mathcal{L}(\mathcal{A}_{\{0, 1\}^* a^* b^*}) = \{0, 1\}^* a^* b^*$.

**Theorem 1 (PDA to fixed $3$-state complete DFA).** *The variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$ in which the target NFA is fixed to $\mathcal{A}_{a^* b^*}$ and the threshold $t \geqslant 0$ is given in binary is $\mathrm{coNP}$-hard.*

**Theorem 2 (DPDA to fixed $4$-state complete DFA).** *The variant of $\mathrm{TED}(\mathrm{DPDA}, \mathrm{DFA})$ in which the target DFA is fixed to $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ and the threshold $t \geqslant 0$ is given in binary is $\mathrm{coNP}$-hard.*

**Corollary 3 (Conditional Refutation of Conjecture 3.9).** *Since $\mathrm{DPDA} \subseteq \mathrm{PDA}$ and $\mathrm{DFA} \subseteq \mathrm{NFA}$, Conjecture 3.9 of Chatterjee–Henzinger–Ibsen-Jensen–Otop (2017) fails unless $\mathrm{P} = \mathrm{NP}$.*

---

## 2. Exact Edit-Distance Potential Lemmas

For any word $u \in \Sigma^*$ and subset $S \subseteq \Sigma$, let $\#_S(u)$ denote the number of occurrences of letters from $S$ in $u$.

**Lemma 1 (Exact Edit Distance to $a^* b^*$).** *For every $A, B \in \mathbb{Z}_{\geqslant 0}$,*
$$ed(b^B a^A,\; a^* b^*) = \min(A, B).$$

*Proof.*
- **Upper bound.** Deleting all $B$ copies of $b$ converts $b^B a^A$ into $a^A \in a^* b^*$ in $B$ edits; deleting all $A$ copies of $a$ converts $b^B a^A$ into $b^B \in a^* b^*$ in $A$ edits. Hence $ed(b^B a^A, a^* b^*) \leqslant \min(A, B)$.
- **Lower bound.** For any word $u \in \Sigma_2^*$, define the potential
  $$\Phi(u) := \min_{u = x y} \left( \#_{\{b\}}(x) + \#_{\{a\}}(y) \right).$$
  1. For every $v = a^p b^q \in a^* b^*$, choosing $x = a^p$ and $y = b^q$ yields $\Phi(v) = 0$.
  2. If $u \to u'$ by a single-letter edit operation, then $\Phi(u) \leqslant \Phi(u') + 1$:
     - *Insertion* ($u = u_1 u_2$, $u' = u_1 \sigma u_2$): take a factorization $u' = x' y'$ attaining $\Phi(u')$; deleting the inserted occurrence of $\sigma$ yields a factorization $u = x y$ with $\#_{\{b\}}(x) \leqslant \#_{\{b\}}(x')$ and $\#_{\{a\}}(y) \leqslant \#_{\{a\}}(y')$, so $\Phi(u) \leqslant \Phi(u') \leqslant \Phi(u') + 1$.
     - *Deletion* ($u = u_1 \sigma u_2$, $u' = u_1 u_2$): take $u' = x' y'$ attaining $\Phi(u')$; re-inserting $\sigma$ at its original position puts $\sigma$ into either $x'$ or $y'$, increasing the sum by at most $1$, so $\Phi(u) \leqslant \Phi(u') + 1$.
     - *Substitution* ($u = u_1 \sigma u_2$, $u' = u_1 \sigma' u_2$): take $u' = x' y'$ attaining $\Phi(u')$; replacing $\sigma'$ back by $\sigma$ alters one letter in either $x'$ or $y'$, increasing the sum by at most $1$, so $\Phi(u) \leqslant \Phi(u') + 1$.
  3. By induction on the length $k$ of an edit sequence from $u$ to $v \in a^* b^*$, we obtain $\Phi(u) \leqslant \Phi(v) + k = k$, hence $ed(u, a^* b^*) \geqslant \Phi(u)$.
  4. For $u = b^B a^A$ and any factorization $u = x y$: either the cut falls inside $b^B$ (so $y$ contains all $A$ copies of $a$, giving $\#_{\{b\}}(x) + \#_{\{a\}}(y) \geqslant A$) or inside $a^A$ (so $x$ contains all $B$ copies of $b$, giving $\#_{\{b\}}(x) + \#_{\{a\}}(y) \geqslant B$). Thus $\Phi(b^B a^A) \geqslant \min(A, B)$, whence $ed(b^B a^A, a^* b^*) = \min(A, B)$. $\blacksquare$

**Lemma 2 (Edit-Distance Bounds to $\{0, 1\}^* a^* b^*$).** *Let $m \geqslant 1$, $x_1, \dots, x_m \in \{0, 1\}$, $r_1, \dots, r_m \in \mathbb{Z}_{\geqslant 0}$, and $A \in \mathbb{Z}_{\geqslant 0}$. Set $B := \sum_{j = 1}^m r_j$ and consider the word*
$$w := x_1 b^{r_1}\, x_2 b^{r_2}\, \dots\, x_m b^{r_m}\, a^A \in \Sigma_4^*.$$
*Then*
$$\min(A, B) \leqslant ed\!\left(w,\; \{0, 1\}^* a^* b^*\right) \leqslant \min(B,\; A + m).$$

*Proof.*
- **Upper bound.** Deleting all $B$ occurrences of $b$ transforms $w$ into $x_1 \dots x_m a^A \in \{0, 1\}^* a^* b^*$ in $B$ edits. Deleting all $m$ bits $x_1, \dots, x_m$ and all $A$ occurrences of $a$ transforms $w$ into $b^B \in \{0, 1\}^* a^* b^*$ in $A + m$ edits. Hence $ed(w, \{0, 1\}^* a^* b^*) \leqslant \min(B, A + m)$.
- **Lower bound.** For any $u \in \Sigma_4^*$, define
  $$\Psi(u) := \min_{u = u_1 u_2 u_3} \left( \#_{\{a, b\}}(u_1) + \#_{\{0, 1, b\}}(u_2) + \#_{\{0, 1, a\}}(u_3) \right).$$
  1. For every $v = v_1 v_2 v_3 \in \{0, 1\}^* a^* b^*$ (with $v_1 \in \{0, 1\}^*$, $v_2 \in a^*$, $v_3 \in b^*$), $\Psi(v) = 0$.
  2. By the identical argument to Lemma 1(2) applied to an optimal $3$-way factorization $u' = u'_1 u'_2 u'_3$, every insertion, deletion, or substitution changes $\Psi$ by at most $1$ ($\Psi(u) \leqslant \Psi(u') + 1$). Hence $ed(u, \{0, 1\}^* a^* b^*) \geqslant \Psi(u)$ for every $u \in \Sigma_4^*$.
  3. Write $w = P \cdot a^A$ where $P := x_1 b^{r_1} \dots x_m b^{r_m}$ contains all $B$ copies of $b$, and take any $3$-way factorization $w = u_1 u_2 u_3$:
     - If the boundary between $u_2$ and $u_3$ lies inside the suffix $a^A$ (including its endpoints), then $P$ is a prefix of $u_1 u_2$, so all $B$ copies of $b$ lie in $u_1 u_2$. Every $b$ in $u_1$ contributes $1$ to $\#_{\{a, b\}}(u_1)$ and every $b$ in $u_2$ contributes $1$ to $\#_{\{0, 1, b\}}(u_2)$, yielding cost at least $B$.
     - Otherwise, the boundary between $u_2$ and $u_3$ lies strictly before the suffix $a^A$ (including the left endpoint $u_1 = u_2 = \epsilon$), so all $A$ copies of $a$ lie in $u_3$, contributing at least $A$ to $\#_{\{0, 1, a\}}(u_3)$.
     Thus $\Psi(w) \geqslant \min(A, B)$, completing the proof. $\blacksquare$

---

## 3. Exact $\epsilon$-Free Binary-Counter Stack Gadget

Because Chatterjee et al.'s PDA model has no $\epsilon$-transitions, we emit exponentially long unary blocks $\sigma^c$ from polynomial-size stack encodings using the following deterministic gadget.

**Lemma 3 ($\epsilon$-Free Binary-Counter Gadget).** *Fix an integer $L \geqslant 0$, a letter $\sigma \in \Sigma$, a state $q_{\mathrm{emit}} \in Q$, and $L + 1$ distinct stack symbols $\mathcal{Z} := \{Z_0, Z_1, \dots, Z_L\} \subseteq \Gamma$. Suppose that for every $Z_r \in \mathcal{Z}$, the sole outgoing transition of $q_{\mathrm{emit}}$ with stack top $Z_r$ (ignoring transitions to a non-accepting trap state $q_{\mathrm{dead}}$ on letters $\sigma' \neq \sigma$) is*
$$(q_{\mathrm{emit}},\; \sigma,\; Z_0,\; q_{\mathrm{emit}},\; \epsilon) \quad (r = 0), \qquad (q_{\mathrm{emit}},\; \sigma,\; Z_r,\; q_{\mathrm{emit}},\; Z_{r - 1} Z_{r - 2} \dots Z_0) \quad (1 \leqslant r \leqslant L).$$
*Define the additive weight $W : \mathcal{Z}^* \to \mathbb{Z}_{\geqslant 0}$ by $W(\epsilon) := 0$, $W(Z_r) := 2^r$, and $W(v_1 v_2) := W(v_1) + W(v_2)$. Let $u \in \Gamma^*$ be any stack word that is either empty or whose rightmost symbol is not in $\mathcal{Z}$, and let $v \in \mathcal{Z}^*$. Then:*
1. *Starting from $(q_{\mathrm{emit}}, u v)$, there is a unique run (avoiding $q_{\mathrm{dead}}$) that stays strictly above stack $u$ until first reaching stack $u$; it has length $W(v)$, reads the exact word $\sigma^{W(v)}$, and terminates at $(q_{\mathrm{emit}}, u)$.*
2. *For every integer $c \in \{0, 1, \dots, 2^{L + 1} - 1\}$ with binary expansion $c = \sum_{r \in \mathrm{bits}(c)} 2^r$ ($\mathrm{bits}(c) \subseteq \{0, \dots, L\}$), the word $\mathrm{enc}_Z(c) := \prod_{r \in \mathrm{bits}(c)} Z_r \in \mathcal{Z}^*$ (in any fixed order, e.g. descending $r$) has length $|\mathrm{enc}_Z(c)| \leqslant L + 1$ and weight $W(\mathrm{enc}_Z(c)) = c$.*

*Proof.* We prove (1) by strong induction on $W(v) \geqslant 0$. If $W(v) = 0$, then $v = \epsilon$ (since $W(Z_r) = 2^r \geqslant 1$ for every $r$), and the unique run of length $0$ stays at $(q_{\mathrm{emit}}, u)$ reading $\epsilon = \sigma^0$. Now suppose $W(v) \geqslant 1$, so $v = v' Z_r$ for some $v' \in \mathcal{Z}^*$ and $r \in \{0, \dots, L\}$. On stack $u v' Z_r$, the rightmost symbol is $Z_r \in \mathcal{Z}$, so the unique non-trap transition reads $\sigma$, stays in $q_{\mathrm{emit}}$, and replaces $Z_r$ with $v_{\mathrm{rep}} := \epsilon$ (if $r = 0$) or $v_{\mathrm{rep}} := Z_{r - 1} \dots Z_0$ (if $r \geqslant 1$). In both cases $v_{\mathrm{rep}} \in \mathcal{Z}^*$ and
$$W(v_{\mathrm{rep}}) = \sum_{s = 0}^{r - 1} 2^s = 2^r - 1 = W(Z_r) - 1,$$
so the new stack above $u$ is $v'' := v' v_{\mathrm{rep}} \in \mathcal{Z}^*$ with $W(v'') = W(v) - 1 < W(v)$. By the induction hypothesis, from $(q_{\mathrm{emit}}, u v'')$ the unique non-trap run reaching $u$ reads $\sigma^{W(v) - 1}$ and ends at $(q_{\mathrm{emit}}, u)$. Prepending the first step gives a unique non-trap run of length $W(v)$ reading $\sigma^{W(v)}$ and ending at $(q_{\mathrm{emit}}, u)$ while keeping the stack strictly above $u$ at all earlier steps. Statement (2) is immediate from $W(Z_r) = 2^r$ and $|\mathrm{bits}(c)| \leqslant L + 1$. $\blacksquare$

---

## 4. Proof of Theorem 1 ($\mathrm{coNP}$-Hardness for $\mathrm{PDA}$ to Fixed $\mathcal{A}_{a^* b^*}$)

We give a polynomial-time many-one reduction from $\overline{\mathrm{Partition}}$ to $\mathrm{TED}(\mathrm{PDA}, \mathcal{A}_{a^* b^*})$ with binary threshold.

Let $(c_1, \dots, c_m)$ ($m \geqslant 1$, $c_j \in \mathbb{Z}_{> 0}$ in binary) be an instance of $\overline{\mathrm{Partition}}$, and let $S := \sum_{j = 1}^m c_j$.

- **Case 1: $S$ is odd.** Then $(c_1, \dots, c_m)$ is trivially a YES-instance of $\overline{\mathrm{Partition}}$. Output the fixed $2$-state complete PDA $\mathcal{A}_{\{\epsilon\}}$ over $\Sigma_2$ with $\Gamma = \emptyset$, $Q = \{q_0, q_{\mathrm{dead}}\}$, $S_{\mathrm{init}} = \{q_0\}$, $F = \{q_0\}$, all transitions entering $q_{\mathrm{dead}}$, and binary threshold $t := 0$. Then $\mathcal{L}(\mathcal{A}_{\{\epsilon\}}) = \{\epsilon\} \subseteq a^* b^*$, so $ed(\mathcal{L}(\mathcal{A}_{\{\epsilon\}}), a^* b^*) = 0 \leqslant 0$.

- **Case 2: $S = 2T$ is even.** Since $m \geqslant 1$ and $c_j \geqslant 1$, we have $T \geqslant 1$. Let $L := \max_{1 \leqslant j \leqslant m} \lfloor \log_2 c_j \rfloor \geqslant 0$, so $1 \leqslant c_j < 2^{L + 1}$ for all $j$. Construct the $\epsilon$-free PDA $\mathcal{A}_P = (\Sigma_2, \Gamma, Q, \{q_1\}, \delta, \{q_A\})$ as follows:
  - $\Gamma := \{A_0, \dots, A_L\} \cup \{B_0, \dots, B_L\} \cup \{M_1, \dots, M_m\}$.
  - $Q := \{q_1, \dots, q_{m + 1}, q_B, q_A\}$, with initial state $q_1$ and sole accepting state $q_A$.
  - For $\gamma \in \{\perp, A_0, \dots, A_L\}$, write $\mathrm{keep}(\gamma) := \epsilon$ if $\gamma = \perp$ and $\mathrm{keep}(\gamma) := \gamma$ otherwise.
  - Define $\delta$ to consist of the following transitions:
    1. *Choice steps ($1 \leqslant j \leqslant m$, for every $\gamma \in \{\perp, A_0, \dots, A_L\}$):*
       - Branch $j \in I$ (assign $c_j$ to $b$-count): $(q_j,\; b,\; \gamma,\; q_B,\; \mathrm{keep}(\gamma)\, A_0 A_0\, M_j\, \mathrm{enc}_B(c_j))$.
       - Branch $j \notin I$ (assign $c_j$ to $a$-count): $(q_j,\; b,\; \gamma,\; q_B,\; \mathrm{keep}(\gamma)\, A_0 A_0\, \mathrm{enc}_A(c_j)\, M_j)$.
    2. *$b$-emission state $q_B$:*
       - Counter transitions for $\{B_0, \dots, B_L\}$ on letter $b$ as in Lemma 3: $(q_B, b, B_0, q_B, \epsilon)$ and $(q_B, b, B_r, q_B, B_{r - 1} \dots B_0)$ ($1 \leqslant r \leqslant L$).
       - Marker pops ($1 \leqslant j \leqslant m$): $(q_B, b, M_j, q_{j + 1}, \epsilon)$.
    3. *Switch to $a$-phase at $q_{m + 1}$ and $a$-emission at $q_A$:*
       - $(q_{m + 1}, a, A_0, q_A, \epsilon)$ and $(q_{m + 1}, a, A_r, q_A, A_{r - 1} \dots A_0)$ ($1 \leqslant r \leqslant L$).
       - $(q_A, a, A_0, q_A, \epsilon)$ and $(q_A, a, A_r, q_A, A_{r - 1} \dots A_0)$ ($1 \leqslant r \leqslant L$).
  - Set the binary threshold to
    $$t := 2m + T - 1 \geqslant 2.$$

**Polynomial size.** We have $|Q| = m + 3$, $|\Gamma| = 2L + m + 2$, and
$$|\delta| = 2m(L + 2) + (L + 1) + m + 2(L + 1) = (2m + 3)L + 5m + 3.$$
Every transition pushes a string of length at most $L + 5$, so both $|\mathcal{A}_P| = |Q| + |\delta|$ and the total encoding bit-size (including all push strings and the binary threshold $t$) are polynomial in $m + \sum_{j = 1}^m \log_2(c_j + 1)$, and the construction runs in polynomial time.

**Exact language characterization.** Trace any accepting run of $\mathcal{A}_P$ from $(q_1, \epsilon)$:
- Inductively for $j = 1, \dots, m$, upon entering $q_j$, the stack $u_{j - 1}$ lies in $\{A_0, \dots, A_L\}^*$ (empty when $j = 1$, non-empty when $j \geqslant 2$). No accepting state has been visited because $q_j, q_B \notin F$.
- At $q_j$, the PDA must read $b$ and choose either branch $j \in I$ or branch $j \notin I$:
  - If $j \in I$, the stack becomes $u_{j - 1} A_0 A_0 M_j \mathrm{enc}_B(c_j)$ in state $q_B$. By Lemma 3, $q_B$ uniquely consumes $b^{c_j}$ to reach stack $u_{j - 1} A_0 A_0 M_j$, then uniquely pops $M_j$ on one further $b$ to enter $q_{j + 1}$ with stack $u_j = u_{j - 1} A_0 A_0$. In step $j$, the PDA reads $b^{c_j + 2}$ and increases the $A$-weight $W_A$ by $2$.
  - If $j \notin I$, the stack becomes $u_{j - 1} A_0 A_0 \mathrm{enc}_A(c_j) M_j$ in state $q_B$; the top is already $M_j$, so $q_B$ uniquely pops $M_j$ on one $b$ to enter $q_{j + 1}$ with stack $u_j = u_{j - 1} A_0 A_0 \mathrm{enc}_A(c_j)$. In step $j$, the PDA reads $b^2$ and increases $W_A$ by $c_j + 2$.
- Upon entering $q_{m + 1}$ after choices $I \subseteq \{1, \dots, m\}$, the PDA has read exactly $b^{B(I)}$ where $B(I) := 2m + \sum_{j \in I} c_j$, and its stack $u_m \in \{A_0, \dots, A_L\}^+$ has weight $W_A(u_m) = A(I) := 2m + \sum_{j \notin I} c_j \geqslant 2m \geqslant 2$ (in particular, $u_m \neq \epsilon$).
- From $(q_{m + 1}, u_m)$, the PDA must read $a$, reducing $W_A$ by $1$ and entering $q_A$. By Lemma 3, from that configuration in $q_A$, the unique run reaching empty stack reads $a^{A(I) - 1}$ and terminates at $(q_A, \epsilon) \in F \times \{\epsilon\}$. Since $q_A$ has no transition on $\perp$ and the stack is non-empty at all earlier steps in $q_A$, this run accepts at and only at $(q_A, \epsilon)$.

Therefore,
$$\mathcal{L}(\mathcal{A}_P) = \left\{ b^{B(I)} a^{A(I)} \;:\; I \subseteq \{1, \dots, m\} \right\}, \qquad B(I) = 2m + \sum_{j \in I} c_j, \quad A(I) = 2m + \sum_{j \notin I} c_j.$$

**Correctness of reduction.** For every $I \subseteq \{1, \dots, m\}$, we have $A(I) + B(I) = 4m + 2T = 2(2m + T)$, so by Lemma 1,
$$ed\!\left(b^{B(I)} a^{A(I)},\; a^* b^*\right) = \min(A(I), B(I)) \leqslant 2m + T,$$
with equality $\min(A(I), B(I)) = 2m + T$ if and only if $A(I) = B(I) = 2m + T$, i.e., $\sum_{j \in I} c_j = T$. Since $\mathcal{L}(\mathcal{A}_P)$ is finite and nonempty,
$$ed(\mathcal{L}(\mathcal{A}_P),\; a^* b^*) \leqslant 2m + T - 1 \iff \forall\, I \subseteq \{1, \dots, m\},\; \sum_{j \in I} c_j \neq T.$$
Thus $(c_1, \dots, c_m) \in \overline{\mathrm{Partition}}$ if and only if $(\mathcal{A}_P, \mathcal{A}_{a^* b^*}, t) \in \mathrm{TED}(\mathrm{PDA}, \mathcal{A}_{a^* b^*})$, proving Theorem 1. $\blacksquare$

---

## 5. Proof of Theorem 2 ($\mathrm{coNP}$-Hardness for $\mathrm{DPDA}$ to Fixed $\mathcal{A}_{\{0, 1\}^* a^* b^*}$)

We strengthen Theorem 1 to deterministic pushdown automata by letting the input bits $x_j \in \{0, 1\}$ drive the choice at state $q_j$, scaling the weights so the $m$ choice bits are strictly dominated by a single unit gap in $\mathrm{Partition}$.

Let $(c_1, \dots, c_m)$ ($m \geqslant 1$, $c_j \in \mathbb{Z}_{> 0}$ in binary) be an instance of $\overline{\mathrm{Partition}}$ with $S := \sum_{j = 1}^m c_j$.

- **Case 1: $S$ is odd.** Output the fixed $2$-state complete DPDA $\mathcal{A}_{\{\epsilon\}}$ over $\Sigma_4$ accepting $\{\epsilon\} \subseteq \{0, 1\}^* a^* b^*$ with threshold $t := 0$ (giving $ed(\{\epsilon\}, \{0, 1\}^* a^* b^*) = 0 \leqslant 0$).

- **Case 2: $S = 2T$ is even ($T \geqslant 1$).** Define the scaling factor and scaled weights
  $$K := 2(m + 1) \geqslant 4, \qquad c'_j := K c_j \quad (1 \leqslant j \leqslant m), \qquad T' := K T,$$
  so $\sum_{j = 1}^m c'_j = 2T'$. Let $L' := \max_{1 \leqslant j \leqslant m} \lfloor \log_2 c'_j \rfloor$, so $1 \leqslant c'_j < 2^{L' + 1}$ for all $j$ and $L' \leqslant \max_j \lfloor \log_2 c_j \rfloor + \lceil \log_2(2m + 2) \rceil$.

  Construct the $\epsilon$-free complete **DPDA** $\mathcal{A}_P^{\mathrm{det}} = (\Sigma_4, \Gamma, Q, \{q_1\}, \delta, \{q_A\})$ as follows:
  - $\Gamma := \{A_0, \dots, A_{L'}\} \cup \{B_0, \dots, B_{L'}\} \cup \{M_1, \dots, M_m\}$.
  - $Q := \{q_1, \dots, q_{m + 1}, q_B, q_A, q_{\mathrm{dead}}\}$, initial state $q_1$ ($|S| = 1$), sole accepting state $q_A$.
  - Define the **total** transition function $\delta : Q \times \Sigma_4 \times (\Gamma \cup \{\perp\}) \to Q \times \Gamma^*$ as follows:
    1. *Choice steps ($1 \leqslant j \leqslant m$, for every $\gamma \in \{\perp, A_0, \dots, A_{L'}\}$):*
       - $\delta(q_j,\; 1,\; \gamma) := (q_B,\; \mathrm{keep}(\gamma)\, A_0\, M_j\, \mathrm{enc}_B(c'_j))$.
       - $\delta(q_j,\; 0,\; \gamma) := (q_B,\; \mathrm{keep}(\gamma)\, A_0\, \mathrm{enc}_A(c'_j)\, M_j)$.
    2. *$b$-emission state $q_B$:*
       - $\delta(q_B, b, B_0) := (q_B, \epsilon)$ and $\delta(q_B, b, B_r) := (q_B, B_{r - 1} \dots B_0)$ ($1 \leqslant r \leqslant L'$).
       - $\delta(q_B, b, M_j) := (q_{j + 1}, \epsilon)$ ($1 \leqslant j \leqslant m$).
    3. *$a$-phase ($q_{m + 1}$ and $q_A$):*
       - $\delta(q_{m + 1}, a, A_0) := (q_A, \epsilon)$ and $\delta(q_{m + 1}, a, A_r) := (q_A, A_{r - 1} \dots A_0)$ ($1 \leqslant r \leqslant L'$).
       - $\delta(q_A, a, A_0) := (q_A, \epsilon)$ and $\delta(q_A, a, A_r) := (q_A, A_{r - 1} \dots A_0)$ ($1 \leqslant r \leqslant L'$).
    4. *Trap completion:* For every triple $(q, \sigma, \gamma) \in Q \times \Sigma_4 \times (\Gamma \cup \{\perp\})$ not listed in (1)–(3) above (including all transitions out of $q_{\mathrm{dead}}$ and all transitions from $(q_A, \sigma, \perp)$), set $\delta(q, \sigma, \gamma) := (q_{\mathrm{dead}}, \epsilon)$.
  - Set the binary threshold to
    $$t := m + T' - 1 \geqslant 4.$$

**Determinism and polynomial size.** Clearly $|S| = 1$ and $\delta$ assigns a unique pair in $Q \times \Gamma^*$ to every element of $Q \times \Sigma_4 \times (\Gamma \cup \{\perp\})$, so $\mathcal{A}_P^{\mathrm{det}} \in \mathrm{DPDA}$ strictly under Chatterjee et al.'s Section 2.1 definition. We have $|Q| = m + 4$, $|\Gamma \cup \{\perp\}| = 2L' + m + 3$, and $|\delta| = 4(m + 4)(2L' + m + 3) = O(m^2 + m L')$, with every push string of length at most $L' + 3$ (since $c'_j = K c_j$ is even, bit $0$ is $0$ and hence $|\mathrm{enc}(c'_j)| \leqslant L'$). Thus both $|\mathcal{A}_P^{\mathrm{det}}|$ and its full bit-encoding size (and the binary threshold $t$) are polynomial in $m + \sum_{j = 1}^m \log_2(c_j + 1)$.

**Exact language characterization.** Since $q_{\mathrm{dead}} \notin F$ is a sink state, any accepting run of $\mathcal{A}_P^{\mathrm{det}}$ must avoid $q_{\mathrm{dead}}$ at every step. Inductively across steps $j = 1, \dots, m$:
- At $q_j$ with stack $u_{j - 1} \in \{A_0, \dots, A_{L'}\}^*$, reading $x_j \in \{0, 1\}$ is the only way to avoid $q_{\mathrm{dead}}$:
  - On $x_j = 1$, the stack becomes $u_{j - 1} A_0 M_j \mathrm{enc}_B(c'_j)$ in $q_B$; by Lemma 3, avoiding $q_{\mathrm{dead}}$ forces reading $b^{c'_j}$ down to $M_j$ and one further $b$ popping $M_j$ into $q_{j + 1}$ with stack $u_j = u_{j - 1} A_0$ (reading $1 b^{1 + c'_j}$ and adding $1$ to $W_A$).
  - On $x_j = 0$, the stack becomes $u_{j - 1} A_0 \mathrm{enc}_A(c'_j) M_j$ in $q_B$; avoiding $q_{\mathrm{dead}}$ forces reading one $b$ popping $M_j$ into $q_{j + 1}$ with stack $u_j = u_{j - 1} A_0 \mathrm{enc}_A(c'_j)$ (reading $0 b$ and adding $1 + c'_j$ to $W_A$).
- Entering $q_{m + 1}$ after choice set $I := \{j \in \{1, \dots, m\} : x_j = 1\}$, the stack $u_m \in \{A_0, \dots, A_{L'}\}^+$ has weight $A(I) := m + \sum_{j \notin I} c'_j \geqslant m \geqslant 1$ (non-empty). Avoiding $q_{\mathrm{dead}}$ at $q_{m + 1}$ and $q_A$ (by Lemma 3) forces reading exactly $a^{A(I)}$ to reach $(q_A, \epsilon) \in F \times \{\epsilon\}$, and any additional letter transitions to $q_{\mathrm{dead}}$.

Hence $\mathcal{L}(\mathcal{A}_P^{\mathrm{det}}) = \{w(I) : I \subseteq \{1, \dots, m\}\}$, where (writing $x_j = \mathbf{1}_{j \in I}$)
$$w(I) := x_1 b^{1 + x_1 c'_1}\, x_2 b^{1 + x_2 c'_2}\, \dots\, x_m b^{1 + x_m c'_m}\, a^{A(I)},$$
with total $b$-count $B(I) := \sum_{j = 1}^m (1 + x_j c'_j) = m + \sum_{j \in I} c'_j$ and total $a$-count $A(I) = m + \sum_{j \notin I} c'_j$.

**Correctness of reduction.** By Lemma 2, for every $I \subseteq \{1, \dots, m\}$,
$$\min(A(I), B(I)) \leqslant ed\!\left(w(I),\; \{0, 1\}^* a^* b^*\right) \leqslant \min(B(I),\; A(I) + m).$$
- **If $\exists\, I \subseteq \{1, \dots, m\}$ with $\sum_{j \in I} c_j = T$ (NO-instance of $\overline{\mathrm{Partition}}$):** Then $\sum_{j \in I} c'_j = \sum_{j \notin I} c'_j = K T = T'$, so $A(I) = B(I) = m + T'$. Therefore
  $$ed\!\left(w(I),\; \{0, 1\}^* a^* b^*\right) \geqslant \min(A(I), B(I)) = m + T' > m + T' - 1 = t,$$
  whence $ed(\mathcal{L}(\mathcal{A}_P^{\mathrm{det}}), \{0, 1\}^* a^* b^*) > t$.
- **If $\forall\, I \subseteq \{1, \dots, m\}$, $\sum_{j \in I} c_j \neq T$ (YES-instance of $\overline{\mathrm{Partition}}$):** Fix any $I \subseteq \{1, \dots, m\}$. Since $\sum_{j \in I} c_j + \sum_{j \notin I} c_j = 2T$ and $\sum_{j \in I} c_j \in \mathbb{Z} \setminus \{T\}$, either $\sum_{j \in I} c_j \leqslant T - 1$ or $\sum_{j \notin I} c_j \leqslant T - 1$.
  - If $\sum_{j \in I} c_j \leqslant T - 1$, then
    $$B(I) \leqslant m + K(T - 1) = m + T' - 2(m + 1) < m + T' - 1 = t,$$
    so $ed(w(I), \{0, 1\}^* a^* b^*) \leqslant B(I) \leqslant t$.
  - If $\sum_{j \notin I} c_j \leqslant T - 1$, then
    $$A(I) + m \leqslant 2m + K(T - 1) = 2m + T' - 2(m + 1) = T' - 2 < m + T' - 1 = t,$$
    so $ed(w(I), \{0, 1\}^* a^* b^*) \leqslant A(I) + m \leqslant t$.
  Thus every $w(I) \in \mathcal{L}(\mathcal{A}_P^{\mathrm{det}})$ satisfies $ed(w(I), \{0, 1\}^* a^* b^*) \leqslant t$, so $ed(\mathcal{L}(\mathcal{A}_P^{\mathrm{det}}), \{0, 1\}^* a^* b^*) \leqslant t$.

Therefore $(c_1, \dots, c_m) \in \overline{\mathrm{Partition}}$ if and only if $(\mathcal{A}_P^{\mathrm{det}}, \mathcal{A}_{\{0, 1\}^* a^* b^*}, t) \in \mathrm{TED}(\mathrm{DPDA}, \mathcal{A}_{\{0, 1\}^* a^* b^*})$, proving Theorem 2. $\blacksquare$

---

## 6. Scope and Non-Claims

- **Established:**
  1. Theorem 1: $\mathrm{coNP}$-hardness of binary-threshold $\mathrm{TED}(\mathrm{PDA}, \mathcal{A}_{a^* b^*})$ for the fixed $3$-state complete DFA $\mathcal{A}_{a^* b^*}$ over $\{a, b\}$.
  2. Theorem 2: $\mathrm{coNP}$-hardness of binary-threshold $\mathrm{TED}(\mathrm{DPDA}, \mathcal{A}_{\{0, 1\}^* a^* b^*})$ for the fixed $4$-state complete DFA $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ over $\{0, 1, a, b\}$ and complete $\epsilon$-free DPDAs.
  3. Corollary 3: Conjecture 3.9 of Chatterjee et al. (2017) fails unless $\mathrm{P} = \mathrm{NP}$.
- **Not claimed:**
  1. We do **not** establish an unconditional refutation (such as $\mathrm{ExpTime}$-hardness), nor $\mathrm{P} \neq \mathrm{NP}$.
  2. We do **not** settle the tight upper bound of fixed-NFA binary-threshold $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$ between $\mathrm{coNP}$ and $\mathrm{ExpTime}$.
  3. We do **not** address Conjecture 5.3 ($\mathrm{FED}(\mathrm{DFA}, \mathrm{DPDA})$ is $\mathrm{coNP}$-complete).
  4. This proof has not undergone external peer review or formal verification in a proof assistant.

---

## 7. Mechanical Verification

The exact pure-integer script [verify.py](verify.py) (zero floating-point, division, or exponentiation operators; verified by its own AST self-audit) checks:

1. Exact edit-distance DP (directly from the DFA transition graphs of $\mathcal{A}_{a^* b^*}$ and $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ via Chatterjee et al. Claim 3.3, without using our potential formulas) confirming Lemma 1 ($ed(b^B a^A, a^* b^*) = \min(A, B)$) on all $676$ pairs $0 \leqslant A, B \leqslant 25$ and Lemma 2 on all constructed DPDA words.
2. Lemma 3 ($\epsilon$-free binary-counter gadget) exhaustively for every integer $0 \leqslant c \leqslant 127$ ($L = 6$).
3. Full simulation of the constructed $\epsilon$-free PDA $\mathcal{A}_P$ (Theorem 1) and total complete $\epsilon$-free DPDA $\mathcal{A}_P^{\mathrm{det}}$ (Theorem 2) directly under Chatterjee et al.'s Section 2.1 transition semantics across $10$ Partition instances (covering YES instances, NO instances, $m = 1$, odd sums, duplicates, and asymmetric splits), verifying:
   - exact determinism ($|S| = 1$, every triple $(q, \sigma, \gamma)$ has out-degree $1$) for Theorem 2,
   - exact size formulas $|Q|, |\Gamma|, |\delta|$,
   - exact equality of accepted languages $\mathcal{L}(\mathcal{A}_P)$ and $\mathcal{L}(\mathcal{A}_P^{\mathrm{det}})$ against the formulas in Sections 4 and 5,
   - exact equivalence between $\overline{\mathrm{Partition}}$ truth value and $ed(\mathcal{L}, \mathcal{L}_{\mathrm{target}}) \leqslant t$ computed by the independent DFA edit-distance DP.

Run command (from the target directory):

```bash
python3 -B -W error -u verify.py
```
