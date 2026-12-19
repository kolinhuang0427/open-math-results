# Proof that Every Unary Language Accepted in Time `o(n log log n)` Under the `weak` Measure Is Regular

## Main Theorem

Recall from Pighizzini (`arXiv:0905.1271v1`, Section 2, lines 221–424) that a **nondeterministic one-tape off-line Turing machine** $M$ has a finite set of states $S$, a single semi-infinite read/write tape whose leftmost squares $1, \dots, n$ initially contain the input string $x \in \Sigma^n$ (with blank on all squares $> n$), moves left, right, or stays stationary at each step (never writing the blank symbol), and halts upon entering an accepting or rejecting state. Under the **`\weak` measure**, for each accepted string $x \in L(M)$,
$$t(x) := \min\{\, t(\mathcal{C}) \mid \mathcal{C} \text{ is an accepting computation of } M \text{ on } x \,\},$$
and $t(x) := 0$ for $x \notin L(M)$; then $t(n) := \max\{ t(x) : |x| = n \}$.

**Theorem.** Let $M$ be a nondeterministic one-tape off-line Turing machine with finite state set $S$ (put $s := \max(|S|, 2)$), accepting a unary language $L \subseteq \{a\}^*$ in time $t(n)$ under the `\weak` measure. If there exists an integer $n_0 \ge 3$ such that
$$t(n) \le \frac{1}{4 \log_2 s} \, n \log_2 \log_2 n \qquad \text{for all } n \ge n_0,$$
then $L$ is regular.

**Corollary (Settles both sentences of Pighizzini's Conjecture, `arXiv:0905.1271v1` Section 5, L1072–1078).**
1. Every unary language accepted by a nondeterministic one-tape off-line Turing machine in time $o(n \log \log n)$ under the `\weak` measure is regular (since $\frac{1}{4 \log_2 s} > 0$ is a constant depending only on $M$).
2. Equivalently, every unary nonregular language requires time $t(n) \notin o(n \log \log n)$ — i.e., $t(n) > \frac{1}{4 \log_2 s} n \log_2 \log_2 n$ (hence $\Omega(n \log \log n)$) **infinitely often** — and in particular $t(n) \notin O(n)$ (strictly more than linear time) under the `\weak` measure. (In fact, this matches Theorem `th:amc`'s $O(n \log \log n)$ upper bound for $\overline{L_{AM}}$ up to a constant factor! Note that under the `\weak` measure $t(a^n) = 0$ whenever $a^n \notin L$, so the lower bound holds infinitely often rather than for all sufficiently large $n$, matching `arXiv:0905.1271v1` L1107–1109.)

*(Remark on tightness of the state-dependent constant: For any fixed machine $M$, the theorem even forces $t(n) > \frac{1}{4 \log_2 s} n \log_2 \log_2 n$ infinitely often whenever $L(M)$ is nonregular. Note that Pighizzini's base-$d$ counter speedup in Theorem `th:amc` lowers the leading time constant to $O(1/\log_2 d)$, but simultaneously stores base-$d$ digits in the finite control so $\log_2 s = \Omega(\log_2 d)$, leaving $t(n) \cdot \log_2 s = \Omega(n \log_2 \log_2 n)$ infinitely often unchanged. Moreover, the argument uses the unary alphabet essentially: pumping and deleting segments over $\{a\}^*$ modifies only the length $n$, whereas over binary alphabets distinct words of the same length need not belong to $L$.)*

---

## Proof

Let $M$, $S$, $s := \max(|S|, 2) \ge 2$, $L \subseteq \{a\}^*$, and $n_0 \ge 3$ be as in the Theorem. For every integer $n \ge 2$, let $b(n) := \lfloor \log_2 n \rfloor + 1$ be the binary bit-length of $n$ (so $2^{b(n) - 1} \le n < 2^{b(n)}$ and $\log_2 n < b(n)$), and define the nondecreasing integer functions
$$U(n) := \bigl\lfloor \sqrt{b(n) - 1} \bigr\rfloor + 1, \qquad D(n) := 6 U(n).$$
Notice that $(U(n) - 1)^2 \le b(n) - 1$ (so $n \ge 2^{(U(n) - 1)^2}$) and $b(n) \le U(n)^2$ (so $\sqrt{\log_2 n} < U(n)$). Put
$$N_0 := \max\!\bigl(n_0,\, 2^{226}\bigr).$$
For every $n \ge N_0$, we have $b(n) - 1 \ge 226 > 15^2$, hence $U(n) \ge 16$.

### Lemma 1 (Elementary $\mathrm{lcm}$ Bound)
For every integer $m \ge 1$, $\mathrm{lcm}(1, 2, \dots, m) \le 4^m$.

*Proof.* We induct strongly on $m$, letting $L_m := \mathrm{lcm}(1, \dots, m)$.
- For $m = 1$: $L_1 = 1 \le 4^1$. For $m = 2$: $L_2 = 2 \le 4^2$.
- For even $m = 2k$ ($k \ge 2$): for any odd prime $p$, $v_p(2k) = v_p(k) \le v_p(L_{2k-1})$; for $p = 2$, $v_2(2k) = 1 + v_2(k) \le 1 + v_2(L_{2k-1})$. Hence $L_{2k} \mid 2 L_{2k-1}$, giving $L_{2k} \le 2 L_{2k-1} \le 2 \cdot 4^{2k-1} < 4^{2k}$.
- For odd $m = 2k + 1$ ($k \ge 1$): we claim $L_{2k+1} \mid L_{k+1} \cdot \binom{2k+1}{k}$. Check each prime $p$: let $a := v_p(L_{2k+1})$. If $a \le v_p(L_{k+1})$ there is nothing to prove. Otherwise $k + 1 < p^a \le 2k + 1$ (so $a \ge 1$). First, $p^{a-1} \le (2k+1)/p \le (2k+1)/2 < k + 1$, so $v_p(L_{k+1}) \ge a - 1$. Second, in base-$p$ addition of $k$ and $k + 1$, we have $k < k + 1 < p^a$ while $k + (k + 1) = 2k + 1 \ge p^a$, so adding $k$ and $k + 1$ produces a carry into the $p^a$-place; by Kummer's theorem (equivalently, $\lfloor (2k+1)/p^a \rfloor - \lfloor k/p^a \rfloor - \lfloor (k+1)/p^a \rfloor = 1 - 0 - 0 = 1$ in Legendre's formula, with every other term $\ge 0$), $v_p\bigl(\binom{2k+1}{k}\bigr) \ge 1$. Thus $v_p\bigl(L_{k+1}\binom{2k+1}{k}\bigr) \ge (a - 1) + 1 = a$, proving the divisibility.

  Since $\binom{2k+1}{k} = \binom{2k+1}{k+1}$ and $\binom{2k+1}{k} + \binom{2k+1}{k+1} \le (1 + 1)^{2k+1} = 2 \cdot 4^k$, we have $\binom{2k+1}{k} \le 4^k$. Because $1 \le k + 1 < 2k + 1$, the induction hypothesis gives
  $$L_{2k+1} \le L_{k+1} \cdot \binom{2k+1}{k} \le 4^{k+1} \cdot 4^k = 4^{2k+1}. \qquad \square$$

### Lemma 2 (Numeric Threshold Inequality)
For every integer $n \ge N_0$ (so $U := U(n) \ge 16$), we have:
1. $n - 1 \ge 12 U \cdot 2^{12 U}$, and
2. $n + 1 \ge 12 U$.

*Proof.* First observe that $2^{2u} \ge 12 u$ for all integers $u \ge 3$ (base $u = 3$: $64 \ge 36$; step: $2^{2(u+1)} = 4 \cdot 2^{2u} \ge 48 u \ge 12(u + 1)$). Since $U \ge 16$, we have $(U - 1)^2 - 1 - 12 U = U(U - 14) \ge 2 U$, and since $n \ge 2^{(U - 1)^2} \ge 2$, we have $n - 1 \ge 2^{(U - 1)^2} - 1 \ge 2^{(U - 1)^2 - 1}$. Therefore
$$n - 1 \ge 2^{12 U} \cdot 2^{(U - 1)^2 - 1 - 12 U} \ge 2^{12 U} \cdot 2^{2 U} \ge 12 U \cdot 2^{12 U},$$
which also immediately yields $n + 1 > n - 1 > 12 U$. $\square$

### Lemma 3 (Crossing-Sequence Pumping and Shrinking on Unary Inputs)
Recall the crossing sequence $cs_{\mathcal{C}}(b) = (q_1, \dots, q_\ell)$ of a halting computation $\mathcal{C}$ of $M$ at boundary $b \in \{1, \dots, n - 1\}$ (between tape square $b$ and square $b + 1$, recording the state entered by $M$ on the $i$-th move crossing boundary $b$; odd $i$ cross left-to-right, even $i$ cross right-to-left).

For every integer $n \ge N_0$ such that $a^n \in L$, there exists a subset $G \subseteq \{1, \dots, n - 1\}$ such that:
1. $|G| \ge \dfrac{n - 1}{4 U(n)}$ (in particular $|G| \ge 3$);
2. for every $b_1, b_2 \in G$ with $b_1 < b_2$, putting $d := b_2 - b_1 \ge 1$:
   - **(shrink)** $a^{n - d} \in L$, and
   - **(pump)** $a^{n + k d} \in L$ for every integer $k \ge 0$;
3. setting $d := \min\{ b' - b : b, b' \in G,\; b < b' \}$, we have $1 \le d \le D(n)$ and $a^{n + k d} \in L$ for every integer $k \ge 0$.

*Proof.* Fix $n \ge N_0$ with $a^n \in L$. Since $n \ge n_0$, by the definition of the `\weak` measure there exists an accepting computation $\mathcal{C}$ of $M$ on $a^n$ with
$$t(\mathcal{C}) \le \frac{1}{4 \log_2 s} \, n \log_2 \log_2 n.$$
In each move of $\mathcal{C}$, the tape head moves left, right, or stays stationary, so it crosses at most one boundary in $\{1, \dots, n - 1\}$. Therefore
$$\sum_{b=1}^{n-1} |cs_{\mathcal{C}}(b)| \le t(\mathcal{C}) \le \frac{1}{4 \log_2 s} \, n \log_2 \log_2 n.$$
Set
$$K_n := \frac{\log_2 \log_2 n}{2 \log_2 s} > 0, \qquad k_n := \lfloor K_n \rfloor \ge 0,$$
(positive since $n \ge 2^{226} > 4$ and $s \ge 2$). Let $B_{\mathrm{bad}} := \{ b \in \{1, \dots, n - 1\} : |cs_{\mathcal{C}}(b)| > k_n \}$ and $B_{\mathrm{good}} := \{1, \dots, n - 1\} \setminus B_{\mathrm{bad}}$. Every $b \in B_{\mathrm{bad}}$ has $|cs_{\mathcal{C}}(b)| \ge k_n + 1 > K_n$, so
$$|B_{\mathrm{bad}}| \cdot K_n \le \sum_{b \in B_{\mathrm{bad}}} |cs_{\mathcal{C}}(b)| \le \frac{1}{2} n K_n$$
(strictly if $|B_{\mathrm{bad}}| \ge 1$). Dividing by $K_n > 0$ gives $|B_{\mathrm{bad}}| < n / 2$; since $|B_{\mathrm{bad}}|$ is an integer, $|B_{\mathrm{bad}}| \le \lfloor (n - 1) / 2 \rfloor$. Therefore
$$|B_{\mathrm{good}}| = (n - 1) - |B_{\mathrm{bad}}| \ge \left\lceil \frac{n - 1}{2} \right\rceil \ge \frac{n - 1}{2}.$$
Every $b \in B_{\mathrm{good}}$ has $|cs_{\mathcal{C}}(b)| \le k_n$. The number of distinct sequences of states from $S$ of length at most $k_n$ is
$$Q_n := \sum_{j=0}^{k_n} |S|^j \le \sum_{j=0}^{k_n} s^j = \frac{s^{k_n + 1} - 1}{s - 1} < \frac{s \cdot s^{k_n}}{s / 2} = 2 s^{k_n} \le 2 s^{K_n} = 2 \cdot 2^{\frac{1}{2} \log_2 \log_2 n} = 2 \sqrt{\log_2 n} < 2 U(n)$$
(using $s \ge 2 \implies s - 1 \ge s/2$, and $\sqrt{\log_2 n} < U(n)$). Note that the empty sequence $()$ (length $0$) is included if $k_n = 0$ or if some boundary is never crossed.

By the pigeonhole principle, there exists a single crossing sequence $c = (q_1, \dots, q_\ell)$ (with $0 \le \ell \le k_n$) such that $G := \{ b \in B_{\mathrm{good}} : cs_{\mathcal{C}}(b) = c \}$ satisfies
$$|G| \ge \frac{|B_{\mathrm{good}}|}{Q_n} \ge \frac{n - 1}{4 U(n)}.$$
By Lemma 2(1), $|G| \ge 3 \cdot 2^{12 U(n)} \ge 3$, establishing (1).

**Proof of (2) (Cut-and-paste, exact verification).** Take any $b_1, b_2 \in G$ with $1 \le b_1 < b_2 \le n - 1$, and write $d := b_2 - b_1 \ge 1$. Decompose the input tape content as $a^n = u v w$ where $u = a^{b_1}$ (squares $1, \dots, b_1$), $v = a^d$ (squares $b_1 + 1, \dots, b_2$), and $w = a^{n - b_2}$ (squares $b_2 + 1, \dots, n$, followed by infinitely many blank squares $> n$). Note $b_1 \ge 1$, so the starting square (square $1$) and left end of the semi-infinite tape lie inside $u$; and $n - b_2 \ge 1$, so the blank tail lies strictly to the right of $b_2$.

In $\mathcal{C}$, the boundary between $u$ and $vw$ and the boundary between $uv$ and $w$ both exhibit the exact same finite crossing sequence $c = (q_1, \dots, q_\ell)$:
- Notice first that $M$ cannot halt in the middle region $v$: if $\ell$ is even then every crossing sequence of length $\ell$ ends on the left of its boundary, so $\mathcal{C}$ halts to the left of $b_1$ (inside $u$); if $\ell$ is odd then $\mathcal{C}$ halts to the right of $b_2$ (inside $w$ or the blank tail). (This includes the case where the accepting state is entered immediately *on* the $\ell$-th crossing move $q_\ell$, which lands on square $b_1$ if $\ell$ is even or square $b_2 + 1$ if $\ell$ is odd, as well as the case $\ell = 0$, where $\mathcal{C}$ never crosses $b_1$ or $b_2$ and accepts entirely within $u$.)
- By `cut-and-paste` (`arXiv:0905.1271v1`, Section 2, L324–338), given any valid halting computation $\mathcal{C}_L$ on $x_L y_L$ and any valid halting computation $\mathcal{C}_R$ on $x_R y_R$ that share the exact same finite crossing sequence $c = (q_1, \dots, q_\ell)$ at the boundaries $(x_L, y_L)$ and $(x_R, y_R)$, splicing the behavior of $\mathcal{C}_L$ on $x_L$ (including the left end of the tape and the initial state at square $1$) with the behavior of $\mathcal{C}_R$ on $y_R$ (including its blank tail) produces a valid halting computation $\widehat{\mathcal{C}}$ on $x_L y_R$ with crossing sequence $c$ at $(x_L, y_R)$: its moves strictly alternate between the finite segments of $\mathcal{C}_L$ in $x_L$ (between crossing $2j$ and crossing $2j+1$, starting with the initial segment before crossing $1$) and the finite segments of $\mathcal{C}_R$ in $y_R$ (between crossing $2j-1$ and crossing $2j$), so there are no causal cycles and total length is finite; moreover, $\widehat{\mathcal{C}}$ matches $\mathcal{C}_L$'s halting outcome if $\ell$ is even (halting in $x_L$) and $\mathcal{C}_R$'s halting outcome if $\ell$ is odd (halting in $y_R$), and it preserves the crossing sequences of $\mathcal{C}_L$ at every boundary inside $x_L$ and of $\mathcal{C}_R$ at every boundary inside $y_R$. (Stationary moves and the prohibition against writing blanks are respected verbatim because every cell executes the exact same local sequence of transitions as in $\mathcal{C}_L$ or $\mathcal{C}_R$.)
- **For (shrink):** apply cut-and-paste to $\mathcal{C}_L = \mathcal{C}$ on $(u)(vw)$ and $\mathcal{C}_R = \mathcal{C}$ on $(uv)(w)$, yielding a valid accepting computation on $u w = a^{n - d}$. Thus $a^{n - d} \in L$.
- **For (pump):** we show by induction on $k \ge 1$ that there exists an accepting computation $\mathcal{C}_k$ of $M$ on $u v^k w = a^{n + (k - 1)d}$ with crossing sequence $c$ at $(u v^k, w)$ (and agreeing with $\mathcal{C}$ on $w$ when $\ell$ is odd, and on $u$ with crossing sequence $c$ at $(u, v^k w)$ when $\ell$ is even). Base $k = 1$: take $\mathcal{C}_1 := \mathcal{C}$. Inductive step ($k \ge 1$): apply cut-and-paste to $\mathcal{C}_L = \mathcal{C}_k$ on $(u v^k)(w)$ and $\mathcal{C}_R = \mathcal{C}$ on $(u)(v w)$ (both having crossing sequence $c$ at the cut). This yields a computation $\mathcal{C}_{k+1}$ on $(u v^k)(v w) = u v^{k+1} w$ that behaves as $\mathcal{C}_k$ on $u v^k$ (hence as $\mathcal{C}$ on $u$ with crossing sequence $c$ at $(u, v^{k+1} w)$) and as $\mathcal{C}$ on $v w$ (hence as $\mathcal{C}$ on $w$ with crossing sequence $c$ at $(u v^{k+1}, w)$). If $\ell$ is even, $\mathcal{C}_k$ accepts in $u v^k$ (hence in $u$), so $\mathcal{C}_{k+1}$ accepts; if $\ell$ is odd, $\mathcal{C}$ accepts in $v w$ (hence in $w$), so $\mathcal{C}_{k+1}$ accepts. Together with $k = 0$ (shrink), this proves $a^{n + m d} \in L$ for all integers $m \ge -1$ (in particular all $m \ge 0$).

*(Note: The accepting computations on $a^{n-d}$ and $a^{n+md}$ do not need to satisfy the runtime bound $t(\mathcal{C}) \le \frac{1}{4\log_2 s} n\log_2\log_2 n$; their mere existence proves membership in $L = L(M)$!)*

**Proof of (3).** List the elements of $G$ in increasing order as $1 \le b_1 < b_2 < \dots < b_r \le n - 1$, where $r := |G| \ge \frac{n - 1}{4 U(n)} \ge 3$. The $r - 1$ positive gaps $b_{j+1} - b_j$ sum to $b_r - b_1 \le n - 2$, so $d := \min_{1 \le j \le r - 1} (b_{j+1} - b_j)$ satisfies $1 \le d \le \frac{n - 2}{r - 1}$. Using $r - 1 \ge \frac{n - 1}{4 U(n)} - 1$ and Lemma 2(2) ($n + 1 \ge 12 U(n)$, equivalently $6((n - 1) - 4 U(n)) \ge 4(n - 2)$), we obtain
$$d \le \frac{n - 2}{r - 1} \le \frac{4 U(n) (n - 2)}{(n - 1) - 4 U(n)} \le 6 U(n) = D(n).$$
By (2)(pump), $a^{n + k d} \in L$ for every integer $k \ge 0$. $\square$

### Lemma 4 (Greedy Arithmetic-Progression Decomposition Terminates Below $2 N_0$)
Define recursively, for $t = 1, 2, \dots$:
- $R_t := \{\, n \in \mathbb{Z}_{\ge N_0} : a^n \in L \,\} \setminus \bigcup_{i=1}^{t-1} A_i$ (with the union empty when $t = 1$).
- If $R_t = \emptyset$, stop.
- Otherwise, let $n_t := \min R_t$ (so $n_t \ge N_0$ and $a^{n_t} \in L$), apply Lemma 3(3) to $n_t$ to obtain an integer $d_t \in \{1, \dots, D(n_t)\}$ such that $a^{n_t + k d_t} \in L$ for all $k \in \mathbb{Z}_{\ge 0}$, and define the arithmetic progression
  $$A_t := \{\, n_t + k d_t : k \in \mathbb{Z}_{\ge 0} \,\}.$$

**Claim.** At every step $t \ge 1$ where $R_t \neq \emptyset$, we have $n_t < 2 N_0$.

*Proof of Claim.* Suppose for contradiction that $R_t \neq \emptyset$ and $n_t \ge 2 N_0$.
- For every $i \in \{1, \dots, t - 1\}$: since $R_t \subseteq R_i$, we have $n_t \in R_i$, so $n_t \ge \min R_i = n_i$; moreover $n_i = n_i + 0 \cdot d_i \in A_i$, so $n_i \notin R_t$ and thus $n_i \neq n_t$. Hence $N_0 \le n_i < n_t$.
- Because $D$ is nondecreasing, $1 \le d_i \le D(n_i) \le D(n_t)$ for every $i \in \{1, \dots, t - 1\}$.
- Define $M_{t-1} := \mathrm{lcm}(d_1, \dots, d_{t-1})$ (with $M_0 := 1$ if $t = 1$). Every $d_i$ divides $\mathrm{lcm}(1, \dots, D(n_t))$, so $M_{t-1} \mid \mathrm{lcm}(1, \dots, D(n_t))$. By Lemma 1,
  $$M_{t-1} \le \mathrm{lcm}\bigl(1, \dots, D(n_t)\bigr) \le 4^{D(n_t)} = 4^{6 U(n_t)} = 2^{12 U(n_t)}$$
  (also holding trivially when $t = 1$, since $1 \le 2^{12 U(n_1)}$).
- Apply Lemma 3(1)–(2) to $n_t$ (valid since $n_t \ge 2 N_0 > N_0$ and $a^{n_t} \in L$) to obtain $G \subseteq \{1, \dots, n_t - 1\}$ with $|G| \ge \frac{n_t - 1}{4 U(n_t)}$.
- Partition $G$ into residue classes modulo $M_{t-1}$. By the pigeonhole principle and Lemma 2(1), some residue class modulo $M_{t-1}$ contains at least
  $$\frac{|G|}{M_{t-1}} \ge \frac{n_t - 1}{4 U(n_t) \cdot 2^{12 U(n_t)}} \ge \frac{12 U(n_t) \cdot 2^{12 U(n_t)}}{4 U(n_t) \cdot 2^{12 U(n_t)}} = 3$$
  elements of $G$. Pick three distinct elements $b_1 < b_2 < b_3$ from this residue class (so $1 \le b_1 < b_2 < b_3 \le n_t - 1$ and $b_1 \equiv b_2 \equiv b_3 \pmod{M_{t-1}}$).
- Put $d' := \min(b_2 - b_1, b_3 - b_2)$, and let $n' := n_t - d'$. Then:
  1. $d' \ge 1$, so $n' < n_t$.
  2. $2 d' \le (b_2 - b_1) + (b_3 - b_2) = b_3 - b_1 \le (n_t - 1) - 1 = n_t - 2 < n_t$, so $d' < n_t / 2$; hence $n' = n_t - d' > n_t / 2 \ge N_0$ (using $n_t \ge 2 N_0$).
  3. By Lemma 3(2)(shrink) applied to whichever adjacent pair $(b_1, b_2)$ or $(b_2, b_3)$ realizes $d'$, we have $a^{n'} \in L$.
  4. $M_{t-1} \mid d'$ (since $b_1 \equiv b_2 \equiv b_3 \pmod{M_{t-1}}$). Consequently, $n' \notin \bigcup_{i=1}^{t-1} A_i$: indeed, if $n' \in A_i$ for some $i \in \{1, \dots, t - 1\}$, then $n' = n_i + k d_i$ for some integer $k \ge 0$; since $d_i \mid M_{t-1}$ and $M_{t-1} \mid d'$, we have $d' = m d_i$ for some integer $m \ge 1$, whence $n_t = n' + d' = n_i + (k + m) d_i \in A_i$, contradicting $n_t \in R_t$.
- Combining (2), (3), and (4), we obtain $n' \in R_t$, contradicting $n' < n_t = \min R_t$! $\square$

### Completion of the Proof of the Theorem
By Lemma 4, the sequence $n_1 < n_2 < \dots$ is strictly increasing (for any $i < t$, $n_t \in R_t \subseteq R_i \setminus \{n_i\}$, hence $n_i = \min R_i < n_t$, independently of the contradiction assumption in Lemma 4) and contained in the finite set $\{N_0, N_0 + 1, \dots, 2 N_0 - 1\}$ (of cardinality $N_0$). Therefore the recursive process must terminate at some step $t^* \le N_0 + 1$ with $R_{t^*} = \emptyset$. Since every $A_i$ satisfies $\{a^m : m \in A_i\} \subseteq L$ by Lemma 3(3), we obtain
$$L = \bigl(L \cap \{a^0, \dots, a^{N_0 - 1}\}\bigr) \;\cup\; \bigcup_{i=1}^{t^* - 1} \bigl\{\, a^{n_i + k d_i} : k \in \mathbb{Z}_{\ge 0} \,\bigr\}.$$
The first term is finite (hence regular), and each $\{a^{n_i + k d_i} : k \in \mathbb{Z}_{\ge 0}\}$ is a unary regular language ($a^{n_i}(a^{d_i})^*$). As a finite union of regular languages, $L$ is regular. $\square$
