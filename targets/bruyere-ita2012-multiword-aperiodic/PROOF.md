# Proof of the Bruyère–Carton–Decan–Gauwin–Wijsen Conjecture (2012): $\mathrm{CERTAIN}(w)$ Is Aperiodic for Every Word $w$

## Theorem

**Theorem 1.** Let $\Sigma$ be any finite nonempty alphabet, let $\overline{\Sigma} = 2^{\Sigma} \setminus \{\emptyset\}$ be the alphabet of nonempty subsets of $\Sigma$, and let $w \in \Sigma^+$ be any nonempty word of length $n = |w| \ge 1$. For a multiword $M = A_0 A_1 \cdots A_{m-1} \in \overline{\Sigma}^*$, let $\mathrm{words}(M) = A_0 \cdot A_1 \cdots A_{m-1} \subseteq \Sigma^m$ (with $\mathrm{words}(\varepsilon) = \{\varepsilon\}$), and let
$$\mathrm{CERTAIN}(w) = \bigl\{\, M \in \overline{\Sigma}^* \;\big|\; \forall x \in \mathrm{words}(M),\; w \text{ is a factor of } x \,\bigr\}.$$
Then $\mathrm{CERTAIN}(w)$ is **aperiodic**, i.e., there exists an integer $K \ge 1$ (depending only on $n = |w|$) such that for all $P, U, Q \in \overline{\Sigma}^*$,
$$P U^K Q \in \mathrm{CERTAIN}(w) \iff P U^{K+1} Q \in \mathrm{CERTAIN}(w).$$
Consequently, by the theorems of Schützenberger (1965) and McNaughton–Papert (1971), $\mathrm{CERTAIN}(w)$ is **first-order definable** over finite words.

In fact, we prove the stronger algebraic statement that the entire transition monoid of the $n$-state prefix-matching (KMP) nondeterministic automaton for $\mathrm{AVOID}(w) = \overline{\Sigma}^* \setminus \mathrm{CERTAIN}(w)$ is aperiodic (group-free).

---

## Preliminaries and Notation

We use $0$-based indexing for finite and bi-infinite words. For a word $w = w[0] w[1] \cdots w[n-1] \in \Sigma^n$ and integers $i, j$, we write $w[i..j]$ for the factor $w[i] w[i+1] \cdots w[j]$ (empty if $i > j$), and $w_i = w[0..i-1]$ for the prefix of length $i$ ($0 \le i \le n$, with $w_0 = \varepsilon$). A finite or bi-infinite word is **$w$-free** (or **avoids $w$**) if it does not contain $w$ as a contiguous factor. For a bi-infinite word $X \in \Sigma^{\mathbb{Z}}$ and $t \in \mathbb{Z}$, we write $X(-\infty..t-1]$ and $X[t..+\infty)$ for its left-infinite prefix ending at index $t-1$ and its right-infinite suffix starting at index $t$, respectively.

Let $\mathrm{AVOID}(w) = \overline{\Sigma}^* \setminus \mathrm{CERTAIN}(w) = \{ M \in \overline{\Sigma}^* \mid \exists x \in \mathrm{words}(M) \text{ that avoids } w \}$. Clearly $\mathrm{CERTAIN}(w)$ is aperiodic if and only if $\mathrm{AVOID}(w)$ is aperiodic.

**Base case $n = 1$.** If $w = a \in \Sigma$, then a multiword $M = A_0 \cdots A_{m-1}$ lies in $\mathrm{CERTAIN}(a)$ if and only if $A_i = \{a\}$ for some $0 \le i < m$. This property depends only on the set of symbols of $\overline{\Sigma}$ occurring in $M$, so for all $P, U, Q \in \overline{\Sigma}^*$, $P U^1 Q \in \mathrm{CERTAIN}(a) \iff P U^2 Q \in \mathrm{CERTAIN}(a)$.

Henceforth we assume **$n = |w| \ge 2$**.

---

## Step 1: The KMP Avoidance NFA and Long-Word Reset

Let $Q_w = \{0, 1, \dots, n - 1\}$. Define the partial deterministic transition function $\delta : Q_w \times \Sigma \rightharpoonup Q_w$ as follows: for $i \in Q_w$ and $c \in \Sigma$,
- if $w_i c = w$ (which occurs only when $i = n - 1$ and $c = w[n - 1]$), then $\delta(i, c)$ is undefined;
- otherwise, $\delta(i, c) \in Q_w$ is the length of the longest proper prefix of $w$ that is a suffix of $w_i c$.

Extend $\delta$ inductively to $\delta^* : Q_w \times \Sigma^* \rightharpoonup Q_w$ by $\delta^*(i, \varepsilon) = i$ and $\delta^*(i, y c) = \delta(\delta^*(i, y), c)$ whenever both are defined.

**Lemma 1 (KMP Invariant and Long-Word Reset).**
1. For every $i \in Q_w$ and $x \in \Sigma^*$, $\delta^*(i, x)$ is defined if and only if $w_i x$ avoids $w$. Whenever it is defined, $\delta^*(i, x)$ equals the length of the longest proper prefix of $w$ that is a suffix of $w_i x$.
2. *(Long-word reset.)* If $|x| \ge n - 1$ and $w_i x$ avoids $w$, then $\delta^*(i, x)$ equals the length of the longest proper prefix of $w$ that is a suffix of the length-$(n - 1)$ suffix of $x$; in particular, $\delta^*(i, x)$ depends only on the last $n - 1$ letters of $x$.

*Proof.*
(1) Proceed by induction on $|x|$. For $x = \varepsilon$, $w_i$ has length $i < n$, so $w_i$ avoids $w$, and its longest suffix that is a proper prefix of $w$ is $w_i$ itself, of length $i = \delta^*(i, \varepsilon)$.

For the inductive step, write $x = y c$ ($y \in \Sigma^*, c \in \Sigma$). If $w_i y$ contains $w$, then $w_i y c$ contains $w$ and $\delta^*(i, y)$ (hence $\delta^*(i, yc)$) is undefined. Suppose now that $w_i y$ avoids $w$, and let $j = \delta^*(i, y) \in Q_w$ be the length of the longest proper prefix of $w$ that is a suffix of $w_i y$.
Let $m \in \{1, \dots, n\}$. If $w_m$ is a suffix of $w_i y c$, then $w_{m-1}$ is a proper prefix of $w$ that is a suffix of $w_i y$; by maximality of $j$, $m - 1 \le j$, so $w_{m-1}$ is a suffix of $w_j$, and hence $w_m = w_{m-1} c$ is a suffix of $w_j c$. Conversely, since $w_j$ is a suffix of $w_i y$, any prefix $w_m$ that is a suffix of $w_j c$ is also a suffix of $w_i y c$. Thus the set of nonempty prefixes of $w$ that are suffixes of $w_i y c$ coincides with the set of nonempty prefixes of $w$ that are suffixes of $w_j c$.
- Because $w_i y$ avoids $w$, $w_i y c$ contains $w$ iff $w = w_n$ is a suffix of $w_i y c$, iff $w_n$ is a suffix of $w_j c$. Since $|w_j c| = j + 1 \le n$, this holds iff $w_j c = w$, which is precisely when $\delta(j, c)$ is undefined.
- Otherwise, $\delta^*(i, yc) = \delta(j, c)$ equals the length of the longest proper prefix of $w$ that is a suffix of $w_j c$, and hence of $w_i y c$.

(2) Any proper prefix of $w$ has length at most $n - 1 \le |x|$. Therefore, a proper prefix of $w$ is a suffix of $w_i x$ if and only if it is a suffix of the length-$(n - 1)$ suffix of $x$. $\square$

Now define the $n$-state NFA $\mathcal{N}_w = (Q_w, \overline{\Sigma}, \Delta, \{0\}, Q_w)$ by $\Delta(i, A) = \{ \delta(i, c) \mid c \in A,\; \delta(i, c) \text{ defined} \}$. To each multiword $M \in \overline{\Sigma}^*$, associate the binary relation (equivalently, $n \times n$ Boolean matrix) $R_M \subseteq Q_w \times Q_w$:
$$(i, j) \in R_M \iff \exists x \in \mathrm{words}(M) \text{ such that } \delta^*(i, x) = j.$$
For all $M_1, M_2 \in \overline{\Sigma}^*$, $R_{M_1 M_2} = R_{M_1} \circ R_{M_2}$ (relational composition), and by Lemma 1(1),
$$M \in \mathrm{AVOID}(w) \iff \exists j \in Q_w \text{ such that } (0, j) \in R_M.$$
For any $U \in \overline{\Sigma}^+$, let $G_U = (Q_w, R_U)$ be the directed graph on vertex set $Q_w$ with edge set $R_U$. Note that $(i, j) \in R_U^m = R_{U^m}$ if and only if there is a directed walk of length $m$ from $i$ to $j$ in $G_U$.

---

## Step 2: Graph-Theoretic Aperiodicity Criterion

Recall that in a finite directed graph $G = (V, E)$, a strongly connected component (SCC) $C \subseteq V$ is **nontrivial** if it contains at least one directed edge (equivalently, at least one directed cycle of length $\ge 1$). The **period** of a nontrivial SCC $C$ is
$$q(C) = \gcd\bigl\{\, \ell \ge 1 \;\big|\; C \text{ contains a closed directed walk of length } \ell \,\bigr\}.$$

**Lemma 2 (Aperiodicity of Graphs with Period-$1$ SCCs).** Let $G = (V, E)$ be a finite directed graph with $|V| = n \ge 1$. If every nontrivial SCC $C$ of $G$ has period $q(C) = 1$, then there exists an integer $k_0 \ge 1$ such that $E^k = E^{k+1}$ for all $k \ge k_0$.

*Proof.* First, fix any nontrivial SCC $C$ of $G$ and any base vertex $u_0 \in C$. Let $S = \{ \ell \ge 1 \mid \text{there is a closed walk in } C \text{ from } u_0 \text{ to } u_0 \text{ of length } \ell \}$. Since $C$ has at least one edge $(x, y)$ and is strongly connected, there is a walk $u_0 \leadsto x \to y \leadsto u_0$, so $S$ is nonempty; clearly $S$ is closed under addition. Let $g = \gcd(S)$. For any closed walk $W$ in $C$ of length $c \ge 1$ based at any vertex $v \in C$, pick walks $P_1 : u_0 \leadsto v$ (length $p_1$) and $P_2 : v \leadsto u_0$ (length $p_2$). If $p_1 + p_2 = 0$, then $v = u_0$ and $c \in S$, so $g \mid c$; otherwise both $p_1 + p_2 \in S$ and $p_1 + c + p_2 \in S$, so $g \mid c$. Thus $g$ divides every closed-walk length in $C$, giving $g \mid q(C) = 1$ and hence $\gcd(S) = 1$.

By Bézout's identity, there exist $s_1, \dots, s_r \in S$ and $c_1, \dots, c_r \in \mathbb{Z}$ with $\sum_{i=1}^r c_i s_i = 1$. Set $P_+ = \sum_{c_i > 0} c_i s_i$ and $P_- = \sum_{c_i < 0} (-c_i) s_i$, so $P_+ - P_- = 1$. If $P_- = 0$, then $1 = P_+ \in S$ and every integer $t \ge 1$ lies in $S$. Otherwise $P_- \ge 1$, both $P_-$ and $P_- + 1 = P_+$ belong to $S$ (being nonempty positive-integer sums of elements of $S$), and every integer $t \ge P_-^2$ can be written $t = a P_- + b$ with $0 \le b < P_-$ and $a \ge P_- > b$, whence $t = (a - b) P_- + b (P_- + 1) \in S$. Setting $M_0 = \max(1, P_-^2)$ and $T_C = M_0 + 2(|C| - 1)$, for any $u, v \in C$ we may choose walks $u \leadsto u_0$ of length $a \le |C| - 1$ and $u_0 \leadsto v$ of length $b \le |C| - 1$; then for every $t \ge T_C$, $t - a - b \ge M_0$ belongs to $S$, yielding a walk in $C$ from $u$ to $v$ of length $t$.

If $G$ has no nontrivial SCCs, then $G$ is acyclic and $E^k = \emptyset = E^{k+1}$ for all $k \ge n$. Otherwise, let $T = \max_C T_C$ over all nontrivial SCCs $C$ of $G$, and set $k_0 = n(T + 2)$. Let $m \ge k_0$ and consider any walk $v_0 \to v_1 \to \cdots \to v_m$ in $G$. Because the SCC condensation of $G$ is a DAG with at most $n$ SCCs, the walk traverses at most $n - 1$ inter-SCC edges, leaving at least $m - (n - 1) > n(T + 1)$ intra-SCC edges partitioned across at most $n$ contiguous runs inside single SCCs. By the pigeonhole principle, some contiguous subwalk $v_a \to \cdots \to v_b$ lies inside a single SCC $C$ and has length $L = b - a \ge T + 2$. Then $C$ is nontrivial and $L - 1 \ge T + 1 > T_C$, so $C$ contains walks from $v_a$ to $v_b$ of both lengths $L + 1$ and $L - 1$. Substituting these subwalks produces walks from $v_0$ to $v_m$ of lengths $m + 1$ and $m - 1$. Thus for every $k \ge k_0$, taking $m = k$ yields $E^k \subseteq E^{k+1}$ and taking $m = k + 1$ yields $E^{k+1} \subseteq E^k$. $\square$

---

## Step 3: Period $q \ge 2$ Forces a Shift Cut-Blocking Bi-Infinite Word

**Lemma 3 (Cut-Blocking Reduction).** Suppose $U = A_0 A_1 \cdots A_{d-1} \in \overline{\Sigma}^d$ ($d \ge 1$) is a multiword such that $G_U = (Q_w, R_U)$ has a nontrivial SCC $C$ of period $q = q(C) \ge 2$. Then there exists a $w$-free periodic bi-infinite word $X \in \Sigma^{\mathbb{Z}}$ such that for every $t \in \mathbb{Z}$, the switched bi-infinite word
$$Y_t \;=\; X(-\infty .. t - 1] \cdot X[t + d .. +\infty)$$
contains $w$ as a factor.

*Proof.* Since $C$ is a nontrivial SCC of period $q \ge 2$, it contains a directed cycle $i_0 \to i_1 \to \cdots \to i_{L-1} \to i_0$ with $L \ge 2$ and $q \mid L$. For each $r \in \{0, 1, \dots, L - 1\}$, since $(i_r, i_{(r+1) \bmod L}) \in R_U$, pick a word $u_r \in \mathrm{words}(U) = A_0 \times \cdots \times A_{d-1}$ such that $\delta^*(i_r, u_r) = i_{(r+1) \bmod L}$.

Set $W = u_0 u_1 \cdots u_{L-1} \in \Sigma^P$, where $P = L d$, and define the $P$-periodic bi-infinite word $X \in \Sigma^{\mathbb{Z}}$ by $X[m] = W[m \bmod P]$ (taking canonical remainders in $\{0, \dots, P - 1\}$). We check three properties:

1. **$X$ is $w$-free.** For every integer $K \ge 1$, following the cycle $K$ times gives $\delta^*(i_0, W^K) = i_0$; by Lemma 1(1), $w_{i_0} W^K$ avoids $w$. Every finite factor of $X$ is a factor of $W^K$ for large $K$, hence avoids $w$.
2. **Alignment with $U$.** For every $m \in \mathbb{Z}$, writing $m \bmod P = r d + \rho$ ($0 \le r < L$, $0 \le \rho < d$), we have $m \bmod d = \rho$ and $X[m] = W[rd + \rho] = u_r[\rho] \in A_\rho = A_{m \bmod d}$.
3. **Every $Y_t$ contains $w$.** Suppose for contradiction that for some $t \in \mathbb{Z}$, $Y_t = X(-\infty..t-1] \cdot X[t + d .. +\infty)$ avoids $w$. Choose integers $A, B \ge 1$ large enough that
   $$-A P + n \le t \qquad \text{and} \qquad B P - d - n \ge t.$$
   Form the finite factor $z$ of $Y_t$:
   $$z \;=\; X[-A P .. t - 1] \cdot X[t + d .. B P - 1].$$
   Both pieces of $z$ have length at least $n$ ($t + AP \ge n$ and $BP - t - d \ge n$), and the total length of $z$ is
   $$|z| = (t + A P) + (B P - t - d) = (A + B) P - d = \bigl((A + B) L - 1\bigr) d.$$
   Because $d \mid P$, for every index $0 \le \ell < |z|$:
   - if $\ell < t + AP$, then $z[\ell] = X[-AP + \ell] \in A_{(-AP + \ell) \bmod d} = A_{\ell \bmod d}$;
   - if $\ell \ge t + AP$, then $z[\ell] = X[\ell - AP + d] \in A_{(\ell - AP + d) \bmod d} = A_{\ell \bmod d}$.

   Hence $z \in \mathrm{words}\bigl(U^{(A+B)L - 1}\bigr)$.

   Next, we verify that $w_{i_0} z$ avoids $w$. Suppose $w$ occurred in $w_{i_0} z$ starting at index $\alpha$. Since $z$ is a factor of the $w$-free word $Y_t$, we cannot have $\alpha \ge i_0$. Thus $0 \le \alpha < i_0$, so the occurrence ends at index $\alpha + n - 1 \le i_0 + n - 2$ and lies entirely within $w_{i_0} \cdot z[0..n-2]$. Because $t + AP \ge n$, the prefix $z[0..n-2]$ equals $X[-AP .. -AP + n - 2] = X[0..n-2]$, which is a prefix of $W^K$ (for $KP \ge n - 1$). Thus $w$ would occur in $w_{i_0} W^K$, contradicting property (1). Therefore $w_{i_0} z$ avoids $w$, and $\delta^*(i_0, z)$ is defined by Lemma 1(1).

   Finally, we compute $\delta^*(i_0, z)$. Since $|z| \ge 2n > n - 1$ and the right piece of $z$ has length $BP - t - d \ge n > n - 1$, the length-$(n - 1)$ suffix of $z$ is $X[BP - (n - 1) .. BP - 1] = X[-(n - 1) .. -1]$. Taking $K \ge n$ so that $|W^K| = KP \ge n - 1$, the length-$(n - 1)$ suffix of $W^K$ is also $X[-(n - 1) .. -1]$. By Lemma 1(2),
   $$\delta^*(i_0, z) = \delta^*(i_0, W^K) = i_0.$$
   Hence $(i_0, i_0) \in R_U^{(A+B)L - 1}$, witnessing a closed walk in $G_U$ based at $i_0 \in C$ of length $(A + B) L - 1$. Every closed walk starting and ending at $i_0$ stays inside the SCC $C$, so $q \mid ((A + B) L - 1)$. Since $q \mid L$, this forces $q \mid 1$, contradicting $q \ge 2$. $\square$

---

## Step 4: Asymmetry of Cut-Blocking Pairs (The Cycle-Induction Lemma)

The heart of the proof is the following elementary combinatorial obstruction, which requires no periodicity assumption and holds over arbitrary alphabets.

**Lemma 4 (Asymmetry of Cut-Blocking Pairs).** Let $w \in \Sigma^n$ ($n \ge 2$), and let $a, b \in \Sigma^{\mathbb{Z}}$ be two $w$-free bi-infinite words such that for every $t \in \mathbb{Z}$, the switched word $a(-\infty..t-1] \cdot b[t..+\infty)$ contains $w$. For each $t \in \mathbb{Z}$, let
$$K(t) = \bigl\{\, k \in \{1, \dots, n - 1\} \;\big|\; a[t - k .. t - 1] = w[0 .. k - 1] \text{ and } b[t .. t + n - k - 1] = w[k .. n - 1] \,\bigr\}.$$
Then $K(t) \neq \emptyset$ for all $t \in \mathbb{Z}$. Let
$$k^* = \max \bigcup_{t \in \mathbb{Z}} K(t) \in \{1, \dots, n - 1\}.$$
Then the prefix $w[0 .. k^* - 1]$ is a factor of $a$, yet $w[0 .. k^* - 1]$ is **not** a factor of $b$.

*Proof.* For each $t \in \mathbb{Z}$, because $a(-\infty..t-1]$ and $b[t..+\infty)$ are $w$-free while their concatenation contains $w$, the occurrence of $w$ must straddle the boundary between $t - 1$ and $t$; hence $K(t) \neq \emptyset$. Since $\bigcup_{t \in \mathbb{Z}} K(t)$ is a nonempty subset of $\{1, \dots, n - 1\}$, its maximum $k^*$ exists, and picking $t_0 \in \mathbb{Z}$ with $k^* \in K(t_0)$ exhibits $a[t_0 - k^* .. t_0 - 1] = w[0 .. k^* - 1]$ as a factor of $a$.

Suppose for contradiction that $w[0 .. k^* - 1]$ also occurs as a factor of $b$, say starting at index $s \in \mathbb{Z}$:
$$b[s + x] = w[x] \qquad \text{for all } x \in \{0, 1, \dots, k^* - 1\}. \tag{1}$$
For every $j \in \{1, 2, \dots, k^*\}$, choose an element $f(j) \in K(s + j)$. By definition of $k^*$, $f(j) \in \{1, 2, \dots, k^*\}$, so $f$ is a self-map of the finite nonempty set $\{1, 2, \dots, k^*\}$. Moreover, $f(j) \in K(s + j)$ gives $b[s + j .. s + j + n - f(j) - 1] = w[f(j) .. n - 1]$. Substituting $x = j + u$ ($0 \le u \le n - f(j) - 1$) yields:
$$b[s + x] = w\bigl[x + f(j) - j\bigr] \qquad \text{for all } x \in \bigl[j,\;\; n - 1 + j - f(j)\bigr]. \tag{2}_j$$

Because $\{1, 2, \dots, k^*\}$ is finite and nonempty, $f$ possesses a directed cycle of distinct elements
$$j_0 \xrightarrow{f} j_1 \xrightarrow{f} \cdots \xrightarrow{f} j_{r-1} \xrightarrow{f} j_0 \qquad (r \ge 1),$$
where $f(j_i) = j_{i+1}$ for $0 \le i \le r - 1$ (setting $j_r = j_0$). Cyclically relabel the cycle so that
$$j_0 = \max\{j_0, j_1, \dots, j_{r-1}\}.$$

We prove by strong induction on $x \in \{0, 1, \dots, n - 1\}$ that $b[s + x] = w[x]$.
- **Base cases ($0 \le x \le k^* - 1$):** Immediate from $(1)$.
- **Inductive step ($k^* \le x \le n - 1$):** Assume $b[s + y] = w[y]$ for all $0 \le y < x$. Define
  $$x_i = x - j_0 + j_i \qquad \text{for } i = 0, 1, \dots, r,$$
  so $x_0 = x_r = x$.
  - For every $i \in \{0, 1, \dots, r - 1\}$, we verify that $x_i$ lies in the valid range $[j_i,\; n - 1 + j_i - f(j_i)]$ of $(2)_{j_i}$:
    - Since $x \ge k^* \ge j_0$, we have $x_i = (x - j_0) + j_i \ge j_i$.
    - Since $f(j_i) = j_{i+1} \le j_0$, we have $x_i + f(j_i) - j_i = x - j_0 + j_{i+1} = x_{i+1} \le x \le n - 1$, so $x_i \le n - 1 + j_i - f(j_i)$.

    Applying $(2)_{j_i}$ at $x_i$ therefore yields
    $$b[s + x_i] = w[x_i + f(j_i) - j_i] = w[x_{i+1}] \qquad \text{for all } i \in \{0, 1, \dots, r - 1\}. \tag{3}$$
  - For every intermediate index $i \in \{1, \dots, r - 1\}$ (vacuous when $r = 1$), because $j_0$ is the unique maximum of the distinct cycle elements $\{j_0, \dots, j_{r-1}\}$, we have $j_i < j_0$, and hence
    $$0 < j_i \le (x - j_0) + j_i = x_i < x.$$
    By the strong induction hypothesis,
    $$w[x_i] = b[s + x_i] \qquad \text{for all } i \in \{1, \dots, r - 1\}. \tag{4}$$

  Chaining $(3)$ and $(4)$ alternately along the cycle gives
  $$b[s + x] = b[s + x_0] \overset{(3)}{=} w[x_1] \overset{(4)}{=} b[s + x_1] \overset{(3)}{=} \cdots \overset{(4)}{=} b[s + x_{r-1}] \overset{(3)}{=} w[x_r] = w[x],$$
  completing the induction.

Thus $b[s .. s + n - 1] = w$, contradicting the hypothesis that $b$ is $w$-free. $\square$

---

## Step 5: Completion of the Proof of Theorem 1

*Proof of Theorem 1.* The case $n = 1$ was established in the Preliminaries; assume $n \ge 2$. Let $U \in \overline{\Sigma}^+$ be any nonempty multiword of length $d = |U| \ge 1$.

We claim that every nontrivial SCC of $G_U = (Q_w, R_U)$ has period $1$. Suppose for contradiction that $G_U$ has a nontrivial SCC $C$ of period $q \ge 2$. By Lemma 3, there exists a $w$-free bi-infinite word $X \in \Sigma^{\mathbb{Z}}$ such that for every $t \in \mathbb{Z}$, $X(-\infty..t-1] \cdot X[t + d .. +\infty)$ contains $w$. Define $a, b \in \Sigma^{\mathbb{Z}}$ by $a[m] = X[m]$ and $b[m] = X[m + d]$ for all $m \in \mathbb{Z}$. Then $a$ and $b$ are $w$-free, and for every $t \in \mathbb{Z}$, $a(-\infty..t-1] \cdot b[t..+\infty) = X(-\infty..t-1] \cdot X[t+d..+\infty)$ contains $w$. By Lemma 4, the prefix $w[0..k^*-1]$ is a factor of $a$ yet not a factor of $b$. However, $b$ is simply a translate of $a$, so $a$ and $b$ have the exact same set of finite factors — a contradiction.

Hence every nontrivial SCC of $G_U$ has period $1$. By Lemma 2, for every $U \in \overline{\Sigma}^+$ there exists $k(U) \ge 1$ such that $R_U^k = R_U^{k+1}$ for all $k \ge k(U)$ (and for $U = \varepsilon$, $R_\varepsilon = \mathrm{id}_{Q_w}$ satisfies $R_\varepsilon^1 = R_\varepsilon^2$). Because the monoid $\mathcal{B}_n$ of all binary relations on $Q_w$ is finite ($|\mathcal{B}_n| = 2^{n^2}$), the set $\{ R_U \mid U \in \overline{\Sigma}^* \}$ is finite; letting $K$ be the maximum of $k(U)$ over all distinct relations $R_U$ (which is bounded above by the maximum index of an aperiodic $n \times n$ Boolean matrix, a constant depending only on $n$), we obtain $R_U^K = R_U^{K+1}$ for all $U \in \overline{\Sigma}^*$.

Therefore, for all $P, U, Q \in \overline{\Sigma}^*$,
$$R_{P U^K Q} = R_P \circ R_U^K \circ R_Q = R_P \circ R_U^{K+1} \circ R_Q = R_{P U^{K+1} Q},$$
so $P U^K Q \in \mathrm{AVOID}(w) \iff P U^{K+1} Q \in \mathrm{AVOID}(w)$, and equivalently
$$P U^K Q \in \mathrm{CERTAIN}(w) \iff P U^{K+1} Q \in \mathrm{CERTAIN}(w).$$
Thus $\mathrm{CERTAIN}(w)$ is aperiodic, hence first-order definable. $\square$

---

## Remarks

1. **Uniformity and NFA-level aperiodicity.** The proof yields a uniform aperiodicity threshold $K = K(n)$ depending only on $n = |w|$ (independent of $|\Sigma|$), and shows that not only the syntactic monoid of $\mathrm{CERTAIN}(w)$ but the entire Boolean-matrix transition monoid of the $n$-state KMP NFA $\mathcal{N}_w$ is aperiodic.
2. **Essential role of the multiword Cartesian-product structure.** Lemma 3 relies critically on the fact that $\mathrm{words}(U) = A_0 \times \cdots \times A_{d-1}$ is closed under single-cut crossover ($u_0 \cdots u_{L-1}$ switching from index $t - 1$ to index $t + d$). If $\mathrm{words}(U)$ is replaced by an arbitrary finite language $L_0 \subseteq \Sigma^d$ not closed under crossover, the transition graph $(Q_w, R_{L_0})$ *can* have period $q \ge 2$: for $w = aba$ ($Q_w = \{0, 1, 2\}$) and $L_0 = \{ab, ba\}$, one has $1 \xrightarrow{ab} 2$ (`aab` avoids `aba`) and $2 \xrightarrow{ba} 1$ (`abba` avoids `aba`), while $1 \xrightarrow{ba} \bot$ (`aba`) and $2 \xrightarrow{ab} \bot$ (`abab`), producing a $2$-cycle $\{1, 2\}$ of period $2$ in $R_{L_0}$. Passing to the smallest enclosing multiword $U = \{a, b\}\{a, b\}$ adds $aa$ ($1 \xrightarrow{aa} 1$) and destroys the $2$-cycle.
3. **Computational verification.** The accompanying zero-float script `verify.py` verifies: (i) full NFA Boolean-matrix monoid aperiodicity and period-$1$ SCCs across all canonical binary ($n = 1..6$), ternary ($n = 1..4$), and quaternary ($n = 1..3$) words plus non-split benchmark words (`abaaba`, `abaabba`, `aabbaab`, `abaababbab`, `abcab`, `abbcaba`, `abacba`); (ii) exact asymmetry ($w[0..k^*-1] \notin \mathrm{Fac}(B)$) of the cut-blocking graph $H(w)$ across all canonical binary ($n = 2..8$) and ternary ($n = 2..5$) words; (iii) exhaustive symbolic verification of the cycle-induction bounds of Lemma 4 for all self-maps $f$ on $\{1, \dots, k^*\}$ ($k^* = 1..5$); and (iv) the $w = aba$, $L_0 = \{ab, ba\}$ negative control.
