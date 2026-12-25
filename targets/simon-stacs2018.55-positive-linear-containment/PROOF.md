# Proof: Complexity of Linear-Set Containment with Strictly Positive Coefficients

## 1. Definitions and Notation

Follow Simon (*STACS 2018*, §2.3, p. 55:3): let $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ and $\mathbb{N} = \{1, 2, 3, \dots\}$. For $m \ge 1$, a vector $c \in \mathbb{N}_0^m$, and a finite set $P \subset \mathbb{N}_0^m$, define:
$$\langle P \rangle = \left\{\sum_{p \in P} a_p p : a_p \in \mathbb{N}_0\right\}, \qquad \langle P \rangle^+ = \left\{\sum_{p \in P} a_p p : a_p \in \mathbb{N}\right\},$$
with the empty-sum convention $\langle \emptyset \rangle = \langle \emptyset \rangle^+ = \{0^m\}$. Put
$$L(c, P) = c + \langle P \rangle, \qquad L^+(c, P) = c + \langle P \rangle^+, \qquad s_P = \sum_{p \in P} p \in \mathbb{N}_0^m$$
(with $s_\emptyset = 0^m$). Note that removing $0^m$ from $P$ (if present) leaves both $\langle P \rangle$ and $\langle P \rangle^+$ unchanged, because $a \cdot 0^m = 0^m$ for all $a \in \mathbb{N}$. Also write $a^m = (a, \dots, a) \in \mathbb{N}_0^m$, $e_i^m$ for the $i$-th standard basis vector in $\mathbb{N}_0^m$, and $[s] = \{1, \dots, s\}$.

The **positive-coefficient linear-set containment problem** asks, given $(m, c, P, d, Q)$ with $c, d \in \mathbb{N}_0^m$ and finite $P, Q \subset \mathbb{N}_0^m$ (with $m = 1$ fixed in the 1-dimensional variants, and numbers encoded either all in binary or all in unary), whether $L^+(c, P) \subseteq L^+(d, Q)$. We also treat the **single-constant variant** $L^+(c, P) \subseteq \langle Q \rangle^+$ (i.e., $d = 0^m$), matching the exact output form of Simon's hardness reductions (Theorems 10 and 13).

*(Remark on exact $\Pi_2^p$ baseline.)* In *STACS 2018* (§1, §2.4, Theorems 10, 13, 14), the standard containment problem $L(c, P) \subseteq L(d, Q)$ is:
- log-complete in $\Pi_2^p$ for multi-dimensional unary encoding (and hence also multi-dimensional binary encoding; $\Pi_2^p$ membership by Chistikov–Haase–Halfon [2] / Huynh [4] cited in *STACS 2018*, §2.4);
- log-complete in $\Pi_2^p$ for 1-dimensional binary encoding (Theorem 13 + Huynh [4]);
- solvable in $\mathsf{P}$ for 1-dimensional unary encoding (Theorem 14).

*(Note on a minor VoR typo.)* In *STACS 2018*, §3, p. 55:5, the display defining $p'_{sj}$ prints $(B'_{sj}, 3 \cdot e_s^s, e_i^s, 1^m)$; from the context ($i = s$), the third component is $e_s^s$.

---

## 2. Basic Lemmas

### Lemma 1 (Exact Shift Identity)
For every $m \ge 1$, every $c \in \mathbb{N}_0^m$, and every finite set $P \subset \mathbb{N}_0^m$,
$$L^+(c, P) = L(c + s_P, P).$$

**Proof.** If $P = \emptyset$, then $s_P = 0^m$ and both sides equal $\{c\}$. Otherwise, the map $(b_p)_{p \in P} \mapsto (b_p + 1)_{p \in P}$ is a bijection from $\mathbb{N}_0^{|P|}$ onto $\mathbb{N}^{|P|}$, and
$$c + \sum_{p \in P} (b_p + 1) p = \left(c + \sum_{p \in P} p\right) + \sum_{p \in P} b_p p = (c + s_P) + \sum_{p \in P} b_p p.$$
Hence $L^+(c, P) = L(c + s_P, P)$. $\blacksquare$

### Lemma 2 (Logspace Iterated Addition and Subtraction)
1. Given $k \ge 0$ non-negative integers $x_1, \dots, x_k$ in binary, each of at most $b \ge 1$ bits (so $0 \le x_i < 2^b$), their sum $S = \sum_{i=1}^k x_i$ is computable in deterministic logspace ($\mathsf{FL}$).
2. Given two non-negative integers $x, y$ in binary (at most $b$ bits each), $x + y$ and (when $x \ge y$) $x - y$ are computable in $\mathsf{FL}$.
3. Given $k \ge 0$ non-negative integers in unary, their sum in unary is computable in $\mathsf{FL}$.
4. Given a finite list of $b$-bit binary integers $y_1, \dots, y_r$, the sum of its *distinct* elements (removing duplicates) is computable in $\mathsf{FL}$.

**Proof.**
1. If $k = 0$, output `0`. If $k \ge 1$, then $0 \le S \le k(2^b - 1) < k \cdot 2^b \le 2^{b + \lceil \log_2 k \rceil}$. Iterate bit index $j = 0, 1, \dots, b + \lceil \log_2 k \rceil - 1$ (from LSB to MSB), maintaining a carry $c_j$ initialized to $c_0 = 0$. At step $j$, scan the input to compute $t_j = c_j + \sum_{i=1}^k \mathrm{bit}_j(x_i)$, output $t_j \bmod 2$, and set $c_{j+1} = \lfloor t_j / 2 \rfloor$. (Note that the binary output is written from LSB to MSB; since the standard $\mathsf{FL}$ transducer convention allows any fixed bit ordering, or by noting the worktape bound holds identically for the fixed-width bit string of length $b + \lceil \log_2 k \rceil$, every bit position $j$ is uniquely determined.) By induction, $0 \le c_j \le k - 1$ for all $j$: if $c_j \le k - 1$, then $t_j \le (k - 1) + k = 2k - 1$, so $\lfloor t_j / 2 \rfloor \le k - 1$. Thus $c_j$, $t_j$, and $j$ use $O(\log(b + k))$ bits of workspace.
2. Special case of (1) for $x + y$; for $x - y$ with $x \ge y$, iterate $j = 0, \dots, b - 1$ from LSB to MSB with a 1-bit borrow $\beta_j \in \{0, 1\}$ ($\beta_0 = 0$), setting $t_j = \mathrm{bit}_j(x) - \mathrm{bit}_j(y) - \beta_j$, outputting $t_j \bmod 2$, and setting $\beta_{j+1} = 1$ if $t_j < 0$ else $0$.
3. Scan the input and copy each tally mark to the output (ignoring separators), using $O(\log N)$ workspace.
4. Run the algorithm of (1), skipping index $i$ whenever a prior scan finds some $i' < i$ with $y_{i'} = y_i$ (pairwise equality uses two index counters and one bit counter, $O(\log(r + b))$ bits). $\blacksquare$

*(Remark on exact bit ordering for composition.)* Since standard logspace reductions compose in $\mathsf{FL}$ (`FL` is closed under composition by recomputing input bits on demand), the LSB-to-MSB output of Lemma 2(1),(2),(4) composes cleanly with any $\mathsf{FL}$ computation (and outputs canonical MSB-to-LSB order if desired by running the fixed-width counter backwards with recomputation).

---

## 3. General Containment $L^+(c, P) \subseteq L^+(d, Q)$

### Theorem 1 (Exact Logspace Equivalence Across All Regimes)
For every $m \ge 1$, $c, d \in \mathbb{N}_0^m$, and finite sets $P, Q \subset \mathbb{N}_0^m$:
1. $L^+(c, P) \subseteq L^+(d, Q) \iff L(c + s_P, P) \subseteq L(d + s_Q, Q)$.
2. $L(c, P) \subseteq L(d, Q) \iff L^+(c + s_Q, P) \subseteq L^+(d + s_P, Q)$.

Both transformations $(m, c, P, d, Q) \mapsto (m, c + s_P, P, d + s_Q, Q)$ and $(m, c, P, d, Q) \mapsto (m, c + s_Q, P, d + s_P, Q)$ preserve the dimension $m$, preserve the encoding (unary $\to$ unary, binary $\to$ binary), and run in $\mathsf{FL}$.

**Proof.**
Part (1) is immediate from Lemma 1: $L^+(c, P) = L(c + s_P, P)$ and $L^+(d, Q) = L(d + s_Q, Q)$.

For part (2), apply part (1) to $(c + s_Q, P, d + s_P, Q)$:
$$L^+(c + s_Q, P) = L(c + s_Q + s_P, P) = L(c, P) + (s_P + s_Q),$$
$$L^+(d + s_P, Q) = L(d + s_P + s_Q, Q) = L(d, Q) + (s_P + s_Q).$$
Since translation $x \mapsto x + (s_P + s_Q)$ is a bijection on $\mathbb{Z}^m$, we have $L(c, P) \subseteq L(d, Q) \iff L(c, P) + (s_P + s_Q) \subseteq L(d, Q) + (s_P + s_Q) \iff L^+(c + s_Q, P) \subseteq L^+(d + s_P, Q)$.

For logspace computability: apply Lemma 2 coordinatewise across $j \in [m]$ to compute $s_P[j]$ and $s_Q[j]$ (using Lemma 2(1),(2) in binary or Lemma 2(3) in unary; note that in unary, $c[j] + s_P[j]$ and $d[j] + s_Q[j]$ are bounded by the total input length, so the output stays polynomial-sized in unary as well), and copy $m, P, Q$ verbatim. $\blacksquare$

### Corollary 1 (Complete Classification of $L^+(c, P) \subseteq L^+(d, Q)$)
Under strictly positive coefficients $\mathbb{N}^{|P|}$ (ruling out $0$-coefficients), the containment problem $L^+(c, P) \subseteq L^+(d, Q)$ has the exact same complexity as $L(c, P) \subseteq L(d, Q)$ in every regime of *STACS 2018*:
1. **Multi-dimensional, unary encoding:** log-complete in $\Pi_2^p$.
2. **Multi-dimensional, binary encoding:** log-complete in $\Pi_2^p$.
3. **1-dimensional, binary encoding:** log-complete in $\Pi_2^p$.
4. **1-dimensional, unary encoding:** in $\mathsf{P}$.

**Proof.**
Parts (1)–(3) follow directly from Theorem 1(1) (upper bounds) and Theorem 1(2) (logspace hardness) combined with the $\Pi_2^p$-completeness of $L(c, P) \subseteq L(d, Q)$ in those three regimes (*STACS 2018*, §2.4 and Theorem 13).

For part (4), first remove $0$ from $P$ and $Q$ if present (preserving $L^+(c, P)$ and $L^+(d, Q)$), so $P, Q \subset \mathbb{N}$. Let $c' = c + s_P \in \mathbb{N}_0$ and $d' = d + s_Q \in \mathbb{N}_0$ (computable in polynomial time in unary), so $L^+(c, P) \subseteq L^+(d, Q) \iff L(c', P) \subseteq L(d', Q)$ by Theorem 1(1).
- If $P = \emptyset$ and $Q = \emptyset$: accept iff $c' = d'$.
- If $P \neq \emptyset$ and $Q = \emptyset$: $L(c', P)$ is infinite while $L(d', \emptyset) = \{d'\}$ is finite, so reject.
- If $P = \emptyset$ and $Q \neq \emptyset$: accept iff $c' \ge d'$ and $c' - d' \in \langle Q \rangle$, decided in polynomial time (since $c'$ is given in unary) by standard dynamic programming on $\{0, 1, \dots, c' - d'\}$.
- If $P \neq \emptyset$ and $Q \neq \emptyset$: both $P, Q \subset \mathbb{N}$ are nonempty and $c', d'$ are in unary of length linear in the input size, so apply *STACS 2018*, Theorem 14 directly in polynomial time. $\blacksquare$

*(Note: In part (4), if a strict positive-input convention requires $c, d \in \mathbb{N}_0$ and $P, Q \subset \mathbb{N}$ nonempty, the first three degenerate bullets are already vacuous.)*

---

## 4. Single-Constant Variant $L^+(c, P) \subseteq \langle Q \rangle^+$ ($d = 0$)

In *STACS 2018*, both Theorem 10 and Theorem 13 produce containment instances whose right-hand side has zero constant vector ($d = 0^m$). Even under the stricter restriction $d = 0^m$ (asking whether $L^+(c, P) \subseteq \langle Q \rangle^+$), log-completeness in $\Pi_2^p$ still holds in both multi-dimensional unary (hence also multi-dimensional binary) and 1-dimensional binary encodings, while 1-dimensional unary remains in $\mathsf{P}$ as a special case of Corollary 1(4).

### Theorem 2 ($\Pi_2^p$-Completeness with $d = 0^m$)
The restricted containment problem $L^+(c, P) \subseteq \langle Q \rangle^+$ (with $c \in \mathbb{N}_0^m$ and finite $P, Q \subset \mathbb{N}_0^m$) is:
1. log-complete in $\Pi_2^p$ in variable dimension with unary encoding (and hence also with binary encoding);
2. log-complete in $\Pi_2^p$ in dimension $1$ with binary encoding (with $c \in \mathbb{N}$ and $P, Q \subset \mathbb{N}$).

**Proof.**
Membership in $\Pi_2^p$ in both parts follows immediately from Corollary 1(1)–(3) (taking $d = 0^m$). It remains to give logspace reductions from the containment problem for simple unary $(+, \cup)$-expressions (*STACS 2018*, Theorem 9).

Let $(E, E')$ be an instance over $\{0, 1\}^m$ ($m \ge 1$) of the form
$$E = \sum_{i=1}^s (B_{i1} \cup B_{i2}), \qquad E' = \sum_{i=1}^s (B'_{i1} \cup B'_{i2}),$$
after padding the shorter expression with $(0^m \cup 0^m)$ (and adding one $(0^m \cup 0^m)$ to both if both had $0$ summands), so $s \ge 1$ and $L(E), L(E') \subseteq \{0, 1, \dots, s\}^m$.

#### Part (1): Multi-dimensional, unary encoding
Set $n := 2s + 1 \ge 3$ and $d := 2m + 2s$. Construct $c, P, P', P''_1, P''_2 \subset \mathbb{N}_0^d$ exactly as in *STACS 2018*, Theorem 10 (with the typo fix $e_s^s$ in $p'_{sj}$):
- $c = (0^m, 2^s, 1^s, 1^m)$ and $P = \{p_{ij} : i \in [s], j \in [2]\}$, where $p_{ij} = (B_{ij}, e_i^s, 0^s, 0^m)$;
- $P' = \{p'_{ij} : i \in [s], j \in [2]\}$, where $p'_{ij} = (B'_{ij}, 3 e_i^s, e_i^s, 0^m)$ for $i < s$ and $p'_{sj} = (B'_{sj}, 3 e_s^s, e_s^s, 1^m)$;
- $P''_1 = \{(0^m, 2 e_i^s, 1^s, 0^m), (0^m, 2 e_i^s, 0^s, 0^m), (0^m, 3 e_i^s, 0^s, 0^m) : i \in [s]\}$;
- $P''_2 = \{(r e_i^m, 0^s, 0^s, e_i^m), (n e_i^m, 0^s, 0^s, 0^m) : i \in [m], r \in \{0, 1, \dots, n - 1\}\}$.

Let $Q := P' \cup P''_1 \cup P''_2$ (as a set). Note that every essential vector in $c + \langle P \rangle$ has all base coordinates in $\{0, \dots, s\} \subset \{0, \dots, n - 1\}$ (since $n = 2s + 1 > s$). Thus Claims 1 and 2 of Theorem 10 hold verbatim, yielding:
$$L(E) \subseteq L(E') \iff c + \langle P \rangle \subseteq \langle Q \rangle.$$
Moreover, the promise (1) holds: every $x = c + \sum_{p \in P} a_p p$ with $a \notin K_s$ is inessential and hence lies in $\langle Q \rangle$. (Note: if $B_{i1} = B_{i2}$ causes $p_{i1} = p_{i2}$ to merge into a single element of the set $P$, then any coefficient vector $a \in \mathbb{N}_0^{|P|} \setminus K_s$ either assigns coefficient $\neq 1$ to some coordinate $i$ — giving $c_{m+i} + a_i \neq 3$ — or assigns $1$ to both $p_{i1}$ and $p_{i2}$ when they are distinct; in every case, $a \notin K_s$ forces some control-1 coordinate $\neq 3$, so $x$ is inessential and lies in $\langle Q \rangle$.)

We now verify $s_Q > s_P$ in every coordinate $\ell \in [d]$ (accounting for possible deduplication inside the sets $P$ and $Q$):
- **Base section** ($\ell = j \in [m]$): each $p_{ij}$ contributes at most $1$, and there are $2s$ pairs $(i, j)$, so $s_P[j] \le 2s$. Meanwhile $(n e_j^m, 0^s, 0^s, 0^m) \in P''_2 \subseteq Q$, so $s_Q[j] \ge n = 2s + 1 > s_P[j]$.
- **Control section 1** ($\ell = m + i$, $i \in [s]$): only $p_{i1}, p_{i2}$ contribute (at most $1$ each), so $s_P[m + i] \le 2$. Meanwhile $(0^m, 2 e_i^s, 0^s, 0^m)$ and $(0^m, 3 e_i^s, 0^s, 0^m)$ are distinct elements of $P''_1 \subseteq Q$, so $s_Q[m + i] \ge 2 + 3 = 5 > s_P[m + i]$.
- **Control section 2** ($\ell = m + s + i$, $i \in [s]$): $s_P[m + s + i] = 0$. Meanwhile the $s$ distinct vectors $(0^m, 2 e_j^s, 1^s, 0^m) \in P''_1 \subseteq Q$ ($j \in [s]$) give $s_Q[m + s + i] \ge s \ge 1 > 0$.
- **Control section 3** ($\ell = m + 2s + j$, $j \in [m]$): $s_P[m + 2s + j] = 0$. Meanwhile the $n$ distinct vectors $(r e_j^m, 0^s, 0^s, e_j^m) \in P''_2 \subseteq Q$ ($r \in \{0, \dots, n - 1\}$) give $s_Q[m + 2s + j] \ge n \ge 3 > 0$.

Define $c' := c + s_Q - s_P \in \mathbb{N}^d$ (strictly positive in every coordinate). By Lemma 1,
$$L^+(c', P) = c' + s_P + \langle P \rangle = c + s_Q + \langle P \rangle, \qquad \langle Q \rangle^+ = s_Q + \langle Q \rangle.$$
By injectivity of translation by $s_Q$,
$$L^+(c', P) \subseteq \langle Q \rangle^+ \iff c + \langle P \rangle \subseteq \langle Q \rangle \iff L(E) \subseteq L(E').$$
Every coordinate of $s_P$, $s_Q$, and $c'$ is $O(n^2) = O(s^2)$ and is computed in $\mathsf{FL}$ in unary (by Lemma 2(3),(4), deduplicating $P$ and $P'$ via pairwise comparison). This proves part (1) (and binary hardness follows immediately since unary-to-binary conversion is in $\mathsf{FL}$).

#### Part (2): 1-dimensional, binary encoding
Start from $(c, P, Q)$ of part (1) with dimension $d = 2m + 2s \ge 4$. Let $A \in \{0, 1\}^{d \times |P|}$ and $A' \in \mathbb{N}_0^{d \times |Q|}$ have the elements of $P$ and $Q$ as columns, respectively. Apply the aggregation construction of *STACS 2018*, Lemma 12 (with eq. (10) and choice (6)):
- Since $A$ has entries in $\{0, 1\}$ and contains at least one $1$ (in control section 1, as $s \ge 1$), set $u := 1$. The right-hand side of eq. (10) is $b = c + s \cdot 1^d$, so $1 \le s \le b_j \le s + 2$ for every $j \in [d]$. (Every row of $((uJ - A)\ A')$ has a positive entry because $P' \cup P''_1 \cup P''_2$ covers every row with at least one positive entry; note moreover that $t_1 = 1 + \max(b_1, b_2)$ and $t_2 = 1 + t_1$ satisfy all three conditions of Lemma 11 independently of the entries of $A'$: $\gcd(t_1, t_1 + 1) = 1$, $t_1 \nmid b_2$ and $t_2 \nmid b_1$ since $1 \le b_1, b_2 < t_1 < t_2$, and $t_1 > b_2 \ge b_2 - a_2$, $t_2 > b_1 \ge b_1 - a_1$ for all $a_1, a_2 \ge 0$.)
- Pair equations in $L := \lceil \log_2 d \rceil$ stages (leaving any single unpaired equation unchanged at that stage), obtaining positive aggregation coefficients $t_1^*, \dots, t_d^* \in \mathbb{N}$ in $\mathsf{FL}$ (by Lemma 12).
- **Explicit upper bound on $t_j^*$:** Let $B_0 := s + 2 \ge 3$ and $B_\ell := 4 B_{\ell - 1}^2$ for $\ell \ge 1$. By induction on $\ell$, every equation RHS after stage $\ell$ is at most $B_\ell$: when pairing $(b_1, b_2)$ with $1 \le b_1, b_2 \le B_{\ell - 1}$, we have $t_1 \le B_{\ell - 1} + 1$ and $t_2 \le B_{\ell - 1} + 2$, so
  $$t_1 b_1 + t_2 b_2 \le (2 B_{\ell - 1} + 3) B_{\ell - 1} \le 3 B_{\ell - 1}^2 < 4 B_{\ell - 1}^2 = B_\ell$$
  (using $B_{\ell - 1} \ge 3$), and an unpaired equation satisfies $b \le B_{\ell - 1} < B_\ell$. Thus $4 B_\ell = (4 B_{\ell - 1})^2$, yielding $4 B_L = (4 B_0)^{2^L}$. Since $2^L < 2d$ for all $d \ge 1$, we get $B_L < (4(s + 2))^{2d}$. Because every initial $b_j \ge 1$ and every multiplier is $\ge 1$, each $t_j^*$ satisfies $1 \le t_j^* \le t_j^* b_j \le B_L < (4(s + 2))^{2d}$.

Now set
$$K := d + (2d + 2)\lceil \log_2(4(s + 2)) \rceil$$
and define the $K + 1$ padding vectors $w_k := (2^k n e_1^m, 0^s, 0^s, 0^m)$ for $k = 0, 1, \dots, K$, and $\widetilde{Q} := Q \cup \{w_0, \dots, w_K\}$.
- **Validity of $\widetilde{Q}$:** Enlarging $P''_2$ preserves Claim 1 immediately. Because each $w_k$ has first base coordinate $2^k n \ge n = 2s + 1 > s$, no $w_k$ can participate in any representation of an essential vector (whose base coordinates are all $\le s$), so Claim 2 and promise (1) remain valid. Hence $L(E) \subseteq L(E') \iff c + \langle P \rangle \subseteq \langle \widetilde{Q} \rangle$.
- **Aggregation with the same $t_1^*, \dots, t_d^*$:** Because $t_1, t_2$ depend only on $b$ (and satisfy Lemma 11's conditions regardless of $A'$), the exact same weights $t_1^*, \dots, t_d^*$ apply to $(c, A, \widetilde{A}')$ (where $\widetilde{A}'$ has columns $\widetilde{Q}$). Define
  $$c_0 := \sum_{j=1}^d t_j^* c_j \in \mathbb{N}, \qquad U := \left\{\sum_{j=1}^d t_j^* p_j : p \in P\right\} \subset \mathbb{N}, \qquad U' := \left\{\sum_{j=1}^d t_j^* q_j : q \in \widetilde{Q}\right\} \subset \mathbb{N}.$$
  (Every $p \in P$ and $q \in \widetilde{Q}$ is nonzero and every $t_j^* \ge 1$, so $U, U' \subset \mathbb{N}$; likewise $c_0 \ge 1$.) By Lemma 12 (as in Theorem 13),
  $$L(E) \subseteq L(E') \iff c_0 + \langle U \rangle \subseteq \langle U' \rangle.$$
- **Positivity of $s_{U'} - s_U$:** First,
  $$s_U = \sum_{u \in U} u \le \sum_{p \in P} \sum_{j=1}^d t_j^* p_j = \sum_{j=1}^d t_j^* s_P[j] \le 2s \sum_{j=1}^d t_j^* \le 2sd B_L.$$
  Using $d \le 2^d$, $2s < (4(s + 2))^2$, and $B_L < (4(s + 2))^{2d}$, we obtain
  $$s_U < 2^d (4(s + 2))^{2d + 2} \le 2^K.$$
  On the other hand, the images of $w_0, \dots, w_K$ under aggregation are $2^k n t_1^*$ ($k = 0, \dots, K$). Because $n t_1^* \ge 3$, these $K + 1$ integers are strictly increasing and therefore pairwise distinct elements of $U'$. Hence
  $$s_{U'} = \sum_{u' \in U'} u' \ge \sum_{k=0}^K 2^k n t_1^* = (2^{K+1} - 1) n t_1^* > 2^K > s_U.$$
- **Final shift:** Set $c'_0 := c_0 + s_{U'} - s_U \in \mathbb{N}$. By Lemma 1, $L^+(c'_0, U) = c_0 + s_{U'} + \langle U \rangle$ and $\langle U' \rangle^+ = s_{U'} + \langle U' \rangle$, so by injectivity of translation by $s_{U'}$,
  $$L^+(c'_0, U) \subseteq \langle U' \rangle^+ \iff c_0 + \langle U \rangle \subseteq \langle U' \rangle \iff L(E) \subseteq L(E').$$
- **Logspace computability:** Computing $t_1^*, \dots, t_d^*$ from $(c, A, A')$ is in $\mathsf{FL}$ (*STACS 2018*, Lemma 12). Computing $K$ (from $d$ and $s$), each image $2^k n t_1^*$ (multiplying $n t_1^*$ by $2^k$, i.e., shifting by $k$ zero bits in binary), the deduplicated sums $s_U, s_{U'}$ (Lemma 2(4)), and $c'_0 = c_0 + s_{U'} - s_U$ (Lemma 2(2)) are all in $\mathsf{FL}$, and all integers have bit-length $O(K + d \log s) = O(d \log s)$, polynomial in the input size.

This completes the proof of Theorem 2. $\blacksquare$
