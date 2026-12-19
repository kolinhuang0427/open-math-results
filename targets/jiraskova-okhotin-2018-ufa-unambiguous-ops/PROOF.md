# Tight Lower Bounds for Unambiguous Operations on Unambiguous Finite Automata

**Primary-source statement** (G. Jirásková and A. Okhotin, *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"*, `hal-01905641v1`, 26 Oct 2018, Table 1 and Section 6 lines `718–721`):

Using the paper's automaton model (lines `140–143`), an NFA is a quintuple $A = (\Sigma, Q, Q_0, \delta, F)$ with $Q_0 \subseteq Q$ and $\delta : Q \times \Sigma \to 2^Q$ (possibly incomplete, no $\varepsilon$-transitions); it is an *unambiguous finite automaton* (UFA) if every word $w \in \Sigma^*$ has at most one accepting computation in $A$. Let $\mathrm{usc}(L)$ denote the minimum number of states in a UFA recognizing $L$. Table 1 states the upper bounds for the three unambiguous operations on UFAs:
- **Disjoint union** ($K \sqcup L$, assuming $K \cap L = \emptyset$): $\mathrm{usc}(K \sqcup L) \le m + n$;
- **Unambiguous concatenation** ($K \cdot L$, assuming every $w \in KL$ has a unique factorization $w = uv$ with $u \in K, v \in L$): $\mathrm{usc}(KL) \le m + n$;
- **Unambiguous Kleene star** ($L^*$, assuming every $w \in L^*$ has a unique factorization $w = u_1 \cdots u_t$ with $t \ge 0$ and $u_i \in L \setminus \{\varepsilon\}$): $\mathrm{usc}(L^*) \le n + 1$.

Section 6 remarks: *"however, it remains to establish matching lower bounds."*

---

## Theorem

Over a binary alphabet $\Sigma = \{a, b\}$, all three upper bounds are tight (with the exact small-parameter exceptions recorded below):

1. **Disjoint union:** For all $m, n \ge 1$ with $\max(m, n) \ge 2$, there exist disjoint languages $K, L \subseteq \{a, b\}^*$ with $\mathrm{usc}(K) = m$ and $\mathrm{usc}(L) = n$ such that $\mathrm{usc}(K \sqcup L) = m + n$. For $m = n = 1$, $\mathrm{usc}(K \sqcup L) \le 1 < 2$ always.
2. **Unambiguous concatenation:** For all $m, n \ge 1$, there exist languages $K, L \subseteq \{a, b\}^*$ whose concatenation $KL$ is unambiguous, with $\mathrm{usc}(K) = m$ and $\mathrm{usc}(L) = n$, such that $\mathrm{usc}(KL) = m + n$.
3. **Unambiguous Kleene star:** For all $n \ge 2$, there exists a language $L \subseteq \{a, b\}^*$ whose Kleene star $L^*$ is unambiguous, with $\mathrm{usc}(L) = n$, such that $\mathrm{usc}(L^*) = n + 1$. For $n = 1$, $\mathrm{usc}(L^*) = 1 < 2$ always.

*(Moreover, in all three cases the witness languages are accepted by incomplete DFAs of sizes $m$ and $n$, so the lower bounds hold even when the input UFAs are restricted to be deterministic and single-initial-state.)*

---

## 1. The Rank Lower Bound Lemma

**Lemma (Hankel rank lower bound).** *Let $L \subseteq \Sigma^*$ be accepted by a UFA $A = (\Sigma, Q, Q_0, \delta, F)$, and let $U = (u_0, \dots, u_{r-1})$ and $V = (v_0, \dots, v_{r-1})$ be tuples of words in $\Sigma^*$. Define the $r \times r$ matrix $H \in \{0, 1\}^{r \times r}$ by $H_{i, j} := \mathbf{1}[u_i v_j \in L]$. Then $|Q| \ge \mathrm{rank}_{\mathbb{Q}}(H)$.*

*Proof.* Define $P \in \mathbb{Z}^{r \times |Q|}$ by letting $P_{i, q}$ be the number of computations of $A$ on $u_i$ starting in $Q_0$ and ending in $q$, and define $S \in \mathbb{Z}^{|Q| \times r}$ by letting $S_{q, j}$ be the number of computations of $A$ on $v_j$ starting in $q$ and ending in $F$. For every $i, j$, the entry $(PS)_{i, j} = \sum_{q \in Q} P_{i, q} S_{q, j}$ equals the total number of accepting computations of $A$ on $u_i v_j$. Because $A$ is unambiguous, this equals $1$ if $u_i v_j \in L$ and $0$ otherwise; thus $H = PS$. Therefore $\mathrm{rank}_{\mathbb{Q}}(H) \le |Q|$. $\square$

*(Remark: The same inequality holds even if $\varepsilon$-transitions are allowed, by restricting to the unique-accepting-path count after discarding any state/edge on an $\varepsilon$-cycle and taking the $\varepsilon$-closure.)*

---

## 2. Disjoint Union ($m + n$)

First check the upper bound: given UFAs $A$ ($m$ states) and $B$ ($n$ states) for disjoint $K$ and $L$, their disjoint union is a UFA with $m + n$ states (using $Q_0 = Q_{0,A} \cup Q_{0,B}$), so $\mathrm{usc}(K \sqcup L) \le m + n$.

For $m = n = 1$: every language with $\mathrm{usc} = 1$ over $\{a, b\}$ is accepted by a 1-state automaton $(\{a, b\}, \{0\}, Q_0, \delta, F)$. If the language is nonempty, we must have $Q_0 = F = \{0\}$, so it contains $\varepsilon$. Thus two nonempty 1-state UFA languages cannot be disjoint; hence at least one of $K, L$ is $\emptyset$, giving $\mathrm{usc}(K \sqcup L) \le 1 < 2$.

Now let $m, n \ge 1$ with $\max(m, n) \ge 2$. By commutativity of disjoint union, assume $n \ge 2$. Define:
- $K_m := (a^m)^* = \{a^{km} : k \ge 0\}$, accepted by the $m$-state UFA $(\{a, b\}, \{0,\dots,m-1\}, \{0\}, \delta_K, \{0\})$ with $\delta_K(i, a) = \{(i + 1) \bmod m\}$ (no $b$-transitions).
- $L_n := \{b^j : j \ge 1,\ j \equiv 1 \pmod n\}$, accepted by the $n$-state UFA $(\{a, b\}, \{0,\dots,n-1\}, \{0\}, \delta_L, \{1\})$ with $\delta_L(i, b) = \{(i + 1) \bmod n\}$ (no $a$-transitions; valid since $n \ge 2$, so $1 \in \{0,\dots,n-1\}$ and $\varepsilon \notin L_n$).

Clearly $K_m \subseteq a^*$ and $L_n \subseteq b^+$, so $K_m \cap L_n = \emptyset$.

For $K_m \sqcup L_n$, form the $(m + n) \times (m + n)$ Hankel matrix $H$ using:
- $u_i := a^i$ ($0 \le i \le m - 1$), $u_{m + r} := b^{r + 1}$ ($0 \le r \le n - 1$);
- $v_j := a^{m - j}$ ($0 \le j \le m - 1$), $v_{m + s} := b^{s'}$ where $s' := n - s$ ($0 \le s \le n - 1$).

Evaluate the four blocks:
- **Top-left ($0 \le i, j \le m - 1$):** $u_i v_j = a^{m + i - j}$. Since $1 \le m + i - j \le 2m - 1$, we have $m \mid (m + i - j) \iff i = j$. Thus this block is $I_m$.
- **Bottom-left ($0 \le r \le n - 1,\ 0 \le j \le m - 1$):** $u_{m+r} v_j = b^{r + 1} a^{m - j}$ contains both $b$ (since $r + 1 \ge 1$) and $a$ (since $m - j \ge 1$), so it lies outside $a^* \cup b^+$. Thus this block is $\mathbf{0}$.
- **Bottom-right ($0 \le r, s \le n - 1$):** $u_{m+r} v_{m+s} = b^{n + 1 + r - s}$. Since $2 \le n + 1 + r - s \le 2n$, we have $n + 1 + r - s \equiv 1 \pmod n \iff r = s$. Thus this block is $I_n$.

Hence $H$ is block upper-triangular with diagonal blocks $I_m$ and $I_n$, so $\det(H) = 1$ and $\mathrm{rank}_{\mathbb{Q}}(H) = m + n$. By the Rank Lemma, $\mathrm{usc}(K_m \sqcup L_n) \ge m + n$, and therefore $\mathrm{usc}(K_m \sqcup L_n) = m + n$. Moreover, the top-left $I_m$ block proves $\mathrm{usc}(K_m) = m$, and the bottom-right $I_n$ block proves $\mathrm{usc}(L_n) = n$. $\square$

---

## 3. Unambiguous Concatenation ($m + n$)

First check the upper bound: given UFAs $A$ ($m$ states) and $B$ ($n$ states) for $K, L$ such that $KL$ is unambiguous, form the standard $\varepsilon$-free NFA concatenation on $Q_A \sqcup Q_B$ with initial set $Q_0 := Q_{0,A}$ always, final set $F := F_A \cup F_B$ if $\varepsilon \in L$ (else $F_B$), all transitions of $A$ and $B$, plus transitions $(q, \sigma, q')$ for every $q \in F_A$, $\sigma \in \Sigma$, and $q' \in \delta_B(Q_{0,B}, \sigma)$. For any $w \in KL$, its factorization $w = uv$ ($u \in K, v \in L$) is unique, and each of $u, v$ has a unique accepting computation in $A, B$ respectively: if $v = \varepsilon$ (so $\varepsilon \in L$), the run finishes at the unique endpoint $q \in F_A$ of $u$ (including $u = \varepsilon$ at $q \in Q_{0,A} \cap F_A$); if $v = \sigma v' \in \Sigma^+$, the first step $q_0 \xrightarrow{\sigma} q'$ of $v$'s unique accepting computation in $B$ is unique, so the jump $(q, \sigma, q')$ from the unique endpoint $q \in F_A$ of $u$ (again including $u = \varepsilon$ at $q \in Q_{0,A} \cap F_A$) followed by the run on $v'$ in $B$ corresponds bijectively to the pair of accepting computations. Hence this $(m + n)$-state NFA is unambiguous and accepts $KL$, giving $\mathrm{usc}(KL) \le m + n$.

For all $m, n \ge 1$, define:
- $K_m := (a^m)^*$, with $\mathrm{usc}(K_m) = m$;
- $L_n := (b^n)^*$, with $\mathrm{usc}(L_n) = n$ (same $m$-state cycle construction with letter $b$).

Then $K_m L_n = \{a^{pm} b^{qn} : p, q \ge 0\}$. Every word $w \in a^* b^*$ has a unique factorization into $a^*$ and $b^*$, so the concatenation $K_m L_n$ is unambiguous.

Form the $(m + n) \times (m + n)$ Hankel matrix $H$ of $K_m L_n$ using:
- $u_i := a^i$ ($0 \le i \le m - 1$), $u_{m + r} := a^m b^{r + 1}$ ($0 \le r \le n - 1$);
- $v_j := a^{m - j}$ ($0 \le j \le m - 1$), $v_{m + s} := b^{n - 1 - s}$ ($0 \le s \le n - 1$).
Check the three blocks (note that $v_{m+n-1} = \varepsilon$, so the top-right block contains a $1$ at $(0, m+n-1)$, which does not affect the determinant since the matrix is block upper-triangular):
- **Top-left ($0 \le i, j \le m - 1$):** $u_i v_j = a^{m + i - j}$, with $1 \le m + i - j \le 2m - 1$, so in $K_m L_n \iff i = j$. Block $= I_m$.
- **Bottom-left ($0 \le r \le n - 1,\ 0 \le j \le m - 1$):** $u_{m+r} v_j = a^m b^{r + 1} a^{m - j}$ contains $b$ before $a$ (since $r + 1 \ge 1$ and $m - j \ge 1$), so is not in $a^* b^*$. Block $= \mathbf{0}$.
- **Bottom-right ($0 \le r, s \le n - 1$):** $u_{m+r} v_{m+s} = a^m b^{n + r - s}$, with $1 \le n + r - s \le 2n - 1$, so in $K_m L_n \iff n \mid (n + r - s) \iff r = s$. Block $= I_n$.

Hence $H$ is block upper-triangular with diagonal blocks $I_m$ and $I_n$, so $\det(H) = 1$ and $\mathrm{rank}_{\mathbb{Q}}(H) = m + n$. Therefore $\mathrm{usc}(K_m L_n) = m + n$ for all $m, n \ge 1$. $\square$

---

## 4. Unambiguous Kleene Star ($n + 1$)

First check the upper bound: given an $n$-state UFA $A = (\Sigma, Q, Q_0, \delta, F)$ such that $L(A)^*$ is unambiguous, add a single new state $s \notin Q$, set $Q_0' = F' = \{s\}$, keep all transitions of $A$, add $(s, \sigma, q')$ for every $q' \in \delta(Q_0, \sigma)$, and add $(q, \sigma, s)$ for every $q$ with $\delta(q, \sigma) \cap F \ne \emptyset$ (plus $(s, \sigma, s)$ whenever $\delta(Q_0, \sigma) \cap F \ne \emptyset$). Then accepting runs on $w \in \Sigma^+$ correspond bijectively to factorizations $w = u_1 \cdots u_t$ into nonempty words $u_i \in L(A) \setminus \{\varepsilon\}$ together with their unique accepting runs in $A$ (since each $u_i$ returns to $s$ cleanly and starts at $s$ cleanly, and $\varepsilon$ has the single run $s$). Hence this $(n+1)$-state NFA is unambiguous and accepts $L(A)^*$, giving $\mathrm{usc}(L(A)^*) \le n + 1$.

For $n = 1$: every language with $\mathrm{usc}(L) = 1$ is $\emptyset$, $\{\varepsilon\}$, or $S^*$ for some nonempty $S \subseteq \Sigma$. Note that for nonempty $S$ and any $s \in S$, $s^2 = s \cdot s = s^2$ has two distinct factorizations into $S^* \setminus \{\varepsilon\}$, so $S^*$ does not have an unambiguous star. Thus the only 1-state UFA languages with unambiguous star are $\emptyset$ and $\{\varepsilon\}$, both giving $L^* = \{\varepsilon\}$ with $\mathrm{usc}(L^*) = 1 < 2$.

Now let $n \ge 2$. Define the $n$-state incomplete DFA (hence UFA) $A_n = (\{a, b\}, \{0, \dots, n - 1\}, \{0\}, \delta_n, \{1\})$ by:
- $\delta_n(0, a) = \{1\}$;
- $\delta_n(i, b) = \{(i + 1) \bmod n\}$ for each $1 \le i \le n - 1$;
- all other transitions empty.

Then $L_n := L(A_n) = a (b^{n-1} a)^*$. Notice $\mathrm{usc}(L_n) = n$: taking $U = (a, ab, \dots, ab^{n-1})$ and $V = (\varepsilon, b^{n-2}a, b^{n-3}a, \dots, ba, a)$ (i.e., $v_0 = \varepsilon$ and $v_j = b^{n - 1 - j} a$ for $1 \le j \le n - 1$), we have $u_0 v_0 = a \in L_n$, $u_0 v_j = a b^{n-1-j} a \notin L_n$ (since $0 \le n - 1 - j \le n - 2$), $u_i v_0 = a b^i \notin L_n$ ($i \ge 1$), and $u_i v_j = a b^{n - 1 + i - j} a \in L_n \iff i = j$ (since $1 \le i, j \le n - 1$ implies $1 \le n - 1 + i - j \le 2n - 3$, equal to $n - 1$ iff $i = j$). Thus this $n \times n$ Hankel submatrix is $I_n$, so $\mathrm{usc}(L_n) = n$.

**Unambiguity of $L_n^*$.** Every word $u \in L_n$ begins with $a$, ends with $a$, contains no factor $aa$, and every maximal run of $b$'s inside $u$ has length exactly $n - 1$. In any concatenation $w = u_1 \cdots u_t$ with $u_1, \dots, u_t \in L_n$ ($t \ge 1$), the factor $aa$ occurs inside $w$ *precisely* at the $t - 1$ boundaries between $u_\ell$ and $u_{\ell + 1}$ (never within any $u_\ell$, and at every boundary since $u_\ell$ ends in $a$ and $u_{\ell+1}$ starts in $a$). Thus $w$ can be split uniquely at every occurrence of $aa$, proving that $L_n^*$ is unambiguous.

**Lower bound $\mathrm{usc}(L_n^*) \ge n + 1$.** Form the $(n + 1) \times (n + 1)$ Hankel matrix $H$ of $L_n^*$ with rows $u_0, \dots, u_n$ and columns $v_0, \dots, v_n$ defined by:
- $u_0 := \varepsilon$, $u_1 := a$, and $u_{1 + i} := a b^i$ for $1 \le i \le n - 1$;
- $v_0 := \varepsilon$, $v_1 := a$, and $v_{1 + j} := b^{n - j} a$ for $1 \le j \le n - 1$.

Check every entry of $H$ (using that a nonempty word $w$ lies in $L_n^*$ iff it begins and ends with $a$ and every maximal run of $b$'s in $w$ has length $n - 1$):
- Row $0$ ($u_0 = \varepsilon$): $u_0 v_0 = \varepsilon \in L_n^*$ ($1$), $u_0 v_1 = a \in L_n^*$ ($1$), and $u_0 v_{1+j} = b^{n-j} a \notin L_n^*$ ($0$, starts with $b$ as $n - j \ge 1$). Thus $r_0 = e_0 + e_1$.
- Row $1$ ($u_1 = a$): $u_1 v_0 = a \in L_n^*$ ($1$), $u_1 v_1 = aa \in L_n^*$ ($1$), and $u_1 v_{1+j} = a b^{n-j} a \in L_n^* \iff n - j = n - 1 \iff j = 1$. Thus $r_1 = e_0 + e_1 + e_2$.
- Rows $2, \dots, n - 1$ ($u_{1+i} = a b^i$ with $1 \le i \le n - 2$): $u_{1+i} v_0 = a b^i \notin L_n^*$ ($0$, ends with $b$), $u_{1+i} v_1 = a b^i a \notin L_n^*$ ($0$, since $i \le n - 2$), and $u_{1+i} v_{1+j} = a b^{n + i - j} a \in L_n^* \iff n + i - j = n - 1 \iff j = i + 1$. Thus $r_{1+i} = e_{2 + i}$.
- Row $n$ ($u_n = a b^{n-1}$): $u_n v_0 = a b^{n-1} \notin L_n^*$ ($0$), $u_n v_1 = a b^{n-1} a \in L_n^*$ ($1$), and $u_n v_{1+j} = a b^{2n - 1 - j} a \notin L_n^*$ ($0$, since $2n - 1 - j \ge n > n - 1$). Thus $r_n = e_1$.

Therefore:
- $r_1 - r_0 = e_2$,
- $r_{1+i} = e_{2 + i}$ for every $1 \le i \le n - 2$,
- $r_n = e_1$,
- $r_0 - r_n = e_0$.

Hence the row span of $H$ over $\mathbb{Q}$ contains all $n + 1$ standard basis vectors $e_0, e_1, \dots, e_n$, so $\mathrm{rank}_{\mathbb{Q}}(H) = n + 1$. By the Rank Lemma, $\mathrm{usc}(L_n^*) \ge n + 1$, and thus $\mathrm{usc}(L_n^*) = n + 1$. $\square$

---

## 5. Verification

Run `.venv/bin/python -B -W error -u targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/verify.py` (pure Python stdlib, exact `Fraction` arithmetic, zero floats). It checks:
1. All three operations' explicit UFA constructions are genuinely unambiguous (zero entries $\ge 2$ in transition-product / path-count DP on all words up to length $8$), match the exact language definitions, and achieve sizes $m + n$, $m + n$, and $n + 1$.
2. Exact $\mathbb{Q}$-rank of the Hankel submatrices for $K_m$, $L_n$, $K_m \sqcup L_n$, $K_m L_n$, and $L_n^*$ equals $m$, $n$, $m + n$, $m + n$, and $n + 1$ respectively across all $1 \le m, n \le 8$ (with $\max(m,n) \ge 2$ for disjoint union, $n \ge 2$ for star), plus exhaustive verification of the $m = n = 1$ / $n = 1$ exceptions.
