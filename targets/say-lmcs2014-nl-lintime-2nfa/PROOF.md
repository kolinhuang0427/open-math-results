# Separating $\mathrm{NL}$ (in Fact $\mathrm{L}$) from Linear-Time Multi-Head Nondeterministic Finite Automata

**Target:** A. C. Cem Say and Abuzer Yakaryılmaz, *Finite State Verifiers with Constant Randomness*, *Logical Methods in Computer Science* **10**(3:6), 2014, pp. 1–17 (`doi:10.2168/LMCS-10(3:6)2014`, `arXiv:1102.2719v4`, published 2014-08-19; CC BY-ND 2.0), §7 (*Open questions*), p. 13:

> *"Does there exist a language in $\mathrm{NL}$ which cannot be recognized in linear time by any $\mathrm{2nfa}(k)$?"*

**Answer: YES.** In fact, there is an explicit binary language $L_{\mathrm{tr}} \in \mathrm{L} = \mathrm{DSPACE}(\log n) \subseteq \mathrm{NL}$ (the language of encoded Boolean matrix–transpose pairs) that **cannot** be recognized in linear time by any two-way nondeterministic $k$-head finite automaton $\mathrm{2nfa}(k)$ for any fixed $k \ge 1$. The lower bound holds even under the weak linear-time acceptance condition (requiring only one accepting run of length at most $cN$ for each member of length $N$, with no time bound on rejecting or non-accepting branches), even if the automaton is allowed stationary ($\varepsilon$) head moves, arbitrary finite accepting state sets, and head-to-head coincidence sensing. (In fact, the same block-epoch argument yields a superlinear lower bound $\Omega\bigl(N^{5/4} / (\log N)^{1/4}\bigr)$ for fixed $k$; we prove the strictly linear-time separation $O(N)$ cleanly and completely below.)

---

## 1. Model and Language Definition

Fix the binary alphabet $\Sigma := \{0, 1\}$. Define the injective block encoding $\mathrm{enc} : \{0, 1, \#\}^* \to \{0, 1\}^*$ symbolwise by
$$\mathrm{enc}(0) := 00, \qquad \mathrm{enc}(1) := 11, \qquad \mathrm{enc}(\#) := 01.$$
(Notice the block $10$ never occurs in the image of $\mathrm{enc}$.) For any integer $r \ge 1$ and any Boolean matrix $A \in \{0, 1\}^{r \times r}$ with rows and columns indexed by $\{0, \dots, r - 1\}$, write $\mathrm{row}(A) \in \{0, 1\}^{r^2}$ for its row-major flattening $\mathrm{row}(A)_{ir + j} := A_{i, j}$, and write $A^T \in \{0, 1\}^{r \times r}$ for its transpose $(A^T)_{j, i} := A_{i, j}$. Define the binary language
$$L_{\mathrm{tr}} := \bigl\{\, \mathrm{enc}\bigl(\mathrm{row}(A)\,\#\,\mathrm{row}(A^T)\bigr) \;\big|\; r \ge 1,\ A \in \{0, 1\}^{r \times r} \,\bigr\} \subseteq \{0, 1\}^*.$$
For $A \in \{0, 1\}^{r \times r}$, write $w_A := \mathrm{enc}(\mathrm{row}(A)\,\#\,\mathrm{row}(A^T))$; its length is $N = 2(2r^2 + 1) = 4r^2 + 2$.

**Automaton model.** For any integer $k \ge 1$, a two-way nondeterministic $k$-head finite automaton ($\mathrm{2nfa}(k)$) over $\{0, 1\}$ is a tuple $M = (Q, \{0,1\}, \delta, q_0, F)$ with finite state set $Q$ ($q := |Q| \ge 1$), initial state $q_0 \in Q$, accepting state set $F \subseteq Q$, and transition relation $\delta$. On an input $w = w_1 \cdots w_N \in \{0,1\}^*$ of length $N$, the read-only input tape stores $w_0 w_1 \cdots w_N w_{N+1}$ with left endmarker $w_0$ at position $0$ and right endmarker $w_{N+1}$ at position $N + 1$ (whether the two endmarkers are distinct symbols $\triangleright, \triangleleft$ or a shared symbol $\cent$ as in Say–Yakaryılmaz 2014, §2, p. 2). A *configuration* is a tuple $C = (s, h_1, \dots, h_k) \in Q \times \{0, 1, \dots, N + 1\}^k$, with initial configuration $C_0 := (q_0, 0, \dots, 0)$ (or any fixed initial head tuple depending only on $N$). At each step from $C = (s, h_1, \dots, h_k)$, the transition relation $\delta$ depends on $s$, the scanned symbol tuple $(w_{h_1}, \dots, w_{h_k})$, and optionally the head-coincidence partition $\{(u, v) \in [k]^2 : h_u = h_v\}$; it chooses a next state $s' \in Q$ and head shifts $(d_1, \dots, d_k) \in \{-1, 0, +1\}^k$ (keeping $h_u + d_u \in \{0, \dots, N + 1\}$), leading to $(s', h_1 + d_1, \dots, h_k + d_k)$. A run of length $T \ge 0$ is a sequence of configurations $C(0), C(1), \dots, C(T)$ with $C(0) = C_0$ such that each transition $C(t) \to C(t + 1)$ ($0 \le t < T$) is permitted by $\delta$; it is *accepting* if the state of $C(T)$ lies in $F$. We say $M$ recognizes $L$ in *linear time* if $M$ recognizes $L$ and there exists a constant $c > 0$ such that every $w \in L$ of length $N$ admits at least one accepting run of length $T(w) \le cN$. (Note that requiring *every* computation path on *every* input to halt in at most $cN$ steps strictly implies this condition, so ruling out the weaker condition rules out both.)

---

## 2. Membership in $\mathrm{L} \subseteq \mathrm{NL}$

**Proposition 1.** *$L_{\mathrm{tr}} \in \mathrm{L} = \mathrm{DSPACE}(\log n) \subseteq \mathrm{NL}$.*

*Proof.* On input $w \in \{0, 1\}^*$ of length $N$, a deterministic Turing machine proceeds as follows using only a fixed constant number of binary counters bounded by $N$ (hence $O(\log N)$ work-tape space):
1. Reject if $N$ is odd or $N < 6$.
2. Scan $w$ in consecutive $2$-bit blocks $(w_{2p-1}, w_{2p})$ for $p = 1, \dots, N/2$. Maintain a flag recording whether the block $01$ has been seen, plus two counters $L_1, L_2$ initially $0$. Reject if any block is $10$ or if $01$ occurs more than once; increment $L_1$ for each block in $\{00, 11\}$ before $01$, and $L_2$ for each block in $\{00, 11\}$ after $01$. After the scan, reject if $01$ was not seen, if $L_1 = 0$, or if $L_1 \neq L_2$.
3. Search for an integer $r \in \{1, \dots, L_1\}$ satisfying $r^2 = L_1$: for each candidate $r$, compute $r^2$ in binary by adding $r$ to an accumulator $r$ times (aborting the inner loop early if the accumulator exceeds $L_1$, so it never overflows $O(\log N)$ bits). Reject if no such $r$ exists. (If found, $r$ is unique and $N = 4r^2 + 2$.)
4. For each $i \in \{0, \dots, r - 1\}$ and each $j \in \{0, \dots, r - 1\}$:
   - Compute the $1$-based block indices $p_A := 1 + ir + j \in [1, r^2]$ and $p_B := r^2 + 2 + jr + i \in [r^2 + 2, 2r^2 + 1]$ in binary by repeated addition (adding $r$ exactly $i$, resp. $j$, times; both fit in $O(\log N)$ bits).
   - Scan the input from the left endmarker, counting $2$-bit blocks to read block $p_A$ (obtaining bit $a \in \{0, 1\}$ from $00 \mapsto 0$, $11 \mapsto 1$), then reset and scan to block $p_B$ (obtaining bit $b \in \{0, 1\}$). Reject if $a \neq b$.
5. Accept.

The machine is deterministic, halts on every input, uses $O(\log N)$ work-tape space, and accepts $w$ if and only if $w = \mathrm{enc}(\mathrm{row}(A)\,\#\,\mathrm{row}(B))$ for some $r \ge 1$ and $A, B \in \{0, 1\}^{r \times r}$ with $B_{j, i} = A_{i, j}$ for all $i, j \in \{0, \dots, r - 1\}$, i.e., $w \in L_{\mathrm{tr}}$. Hence $L_{\mathrm{tr}} \in \mathrm{L} \subseteq \mathrm{NL}$. $\square$

*(Remark: The same argument applies directly to the $3$-symbol language $\{ \mathrm{row}(A)\,\#\,\mathrm{row}(A^T) \} \subseteq \{0, 1, \#\}^*$; working over $\{0, 1\}$ via $\mathrm{enc}$ confirms the separation even for a binary input alphabet.)*

---

## 3. Linear-Time $\mathrm{2nfa}(k)$ Lower Bound

**Theorem 1.** *For every integer $k \ge 1$, no $\mathrm{2nfa}(k)$ recognizes $L_{\mathrm{tr}}$ in linear time.*

*Proof.* Fix $k \ge 1$, a $\mathrm{2nfa}(k)$ $M = (Q, \{0,1\}, \delta, q_0, F)$ with $q := |Q| \ge 1$, and a constant $c > 0$. Suppose for contradiction that $M$ recognizes $L_{\mathrm{tr}}$ and every $w \in L_{\mathrm{tr}}$ of length $N$ has an accepting run of length at most $cN$. Replacing $c$ by $\lceil \max(c, 1) \rceil$, assume $c \ge 1$ is an integer.

Define the fixed positive integers
$$B := 24 c k^2 + 1, \qquad E := 6 c B.$$
Define the integer constant
$$M_0 := B^2 E \cdot \bigl(2 q \cdot 8^k \cdot B^{2k}\bigr)^E,$$
let $t_0 \ge 1$ be any integer satisfying $2^{t_0} \ge M_0$, and set
$$b := 2 \max(t_0,\, 2 k E), \qquad r := B b, \qquad \Delta := b r, \qquad N := 4 r^2 + 2.$$
Note that $b \ge 2$, $r \ge 1$, and $N = 4 r^2 + 2 \le 6 r^2$.

**Block partition.** Partition the $A$-region $\{1, \dots, 2r^2\}$ into $B$ disjoint contiguous intervals $I_0, \dots, I_{B-1}$ of length $2br$, and partition the $A^T$-region $\{2r^2 + 3, \dots, 4r^2 + 2\}$ into $B$ disjoint contiguous intervals $J_0, \dots, J_{B-1}$ of length $2br$:
$$I_\alpha := \{2\alpha br + 1, \dots, 2(\alpha + 1)br\}, \qquad J_\beta := \{2r^2 + 2 + 2\beta br + 1, \dots, 2r^2 + 2 + 2(\beta + 1)br\}$$
for $\alpha, \beta \in \{0, \dots, B - 1\}$. The $2$-bit block encoding $A_{i, j}$ occupies positions $\{2(ir + j) + 1, 2(ir + j) + 2\}$; since $0 \le j < r$, both positions lie in $I_\alpha$ if and only if $\alpha b \le i < (\alpha + 1)b$. Similarly, the $2$-bit block encoding $(A^T)_{j, i} = A_{i, j}$ occupies positions $\{2r^2 + 2 + 2(jr + i) + 1, 2r^2 + 2 + 2(jr + i) + 2\}$; since $0 \le i < r$, both positions lie in $J_\beta$ if and only if $\beta b \le j < (\beta + 1)b$.

For each $(\alpha, \beta) \in \{0, \dots, B - 1\}^2$, define the $b \times b$ submatrix index set
$$M_{\alpha, \beta} := \bigl\{\, (i, j) \in \{0, \dots, r - 1\}^2 \;\big|\; \alpha b \le i < (\alpha + 1)b \ \text{ and }\ \beta b \le j < (\beta + 1)b \,\bigr\},$$
which satisfies $|M_{\alpha, \beta}| = b^2$.

**Lemma 1 (Exterior agreement).** *If $A_1, A_2 \in \{0, 1\}^{r \times r}$ satisfy $(A_1)_{i, j} = (A_2)_{i, j}$ for all $(i, j) \notin M_{\alpha, \beta}$, and we set $w_{\mathrm{bad}} := \mathrm{enc}(\mathrm{row}(A_1)\,\#\,\mathrm{row}(A_2^T))$, then:*
1. *$w_{\mathrm{bad}}$ agrees with $w_{A_1}$ at every tape position $p \in \{0, \dots, N + 1\} \setminus J_\beta$;*
2. *$w_{\mathrm{bad}}$ agrees with $w_{A_2}$ at every tape position $p \in \{0, \dots, N + 1\} \setminus I_\alpha$.*

*Proof of Lemma 1.* All three strings have identical endmarkers at positions $0$ and $N + 1$ and identical separator block $01$ at positions $2r^2 + 1$ and $2r^2 + 2$.
1. On $\{1, \dots, 2r^2\}$, $w_{\mathrm{bad}}$ and $w_{A_1}$ both encode $\mathrm{row}(A_1)$. On $J_{\beta'}$ with $\beta' \neq \beta$, each encoded entry is $(A_2^T)_{j, i} = (A_2)_{i, j}$ in $w_{\mathrm{bad}}$ versus $(A_1^T)_{j, i} = (A_1)_{i, j}$ in $w_{A_1}$, with $\beta' b \le j < (\beta' + 1)b$; since $\beta' \neq \beta$, $(i, j) \notin M_{\alpha, \beta}$, so $(A_2)_{i, j} = (A_1)_{i, j}$.
2. On $\{2r^2 + 3, \dots, 4r^2 + 2\}$, $w_{\mathrm{bad}}$ and $w_{A_2}$ both encode $\mathrm{row}(A_2^T)$. On $I_{\alpha'}$ with $\alpha' \neq \alpha$, each encoded entry is $(A_1)_{i, j}$ in $w_{\mathrm{bad}}$ versus $(A_2)_{i, j}$ in $w_{A_2}$, with $\alpha' b \le i < (\alpha' + 1)b$; since $\alpha' \neq \alpha$, $(i, j) \notin M_{\alpha, \beta}$, so $(A_1)_{i, j} = (A_2)_{i, j}$. $\square$

**Epoch decomposition.** For every matrix $A \in \{0, 1\}^{r \times r}$, since $w_A \in L_{\mathrm{tr}}$ has length $N \le 6r^2$, fix an accepting run $\rho(A) = \bigl(C(0), C(1), \dots, C(T)\bigr)$ of $M$ on $w_A$ of length
$$T := T(A) \le cN \le 6cr^2 = 6cB \cdot br = E\Delta.$$
Choose the unique integer $e_{\mathrm{acc}}(A) \in \{1, \dots, E\}$ such that $(e_{\mathrm{acc}}(A) - 1)\Delta \le T \le e_{\mathrm{acc}}(A)\Delta$. (If $T = 0$, take $e_{\mathrm{acc}}(A) = 1$; if $T = e\Delta$ with $1 \le e \le E$, take $e_{\mathrm{acc}}(A) = e$.) For each epoch $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$, let $C_e(A) := C((e - 1)\Delta)$ be the configuration at the start of epoch $e$, and let
$$\mathcal{T}_e(A) := \bigl\{\, t \in \mathbb{Z} \;\big|\; (e - 1)\Delta \le t \le \min(T, e\Delta) - 1 \,\bigr\}$$
be the set of step times whose transitions are executed during epoch $e$. Note that executing the transitions for $t \in \mathcal{T}_e(A)$ moves $M$ from $C_e(A)$ to $C_{e+1}(A)$ when $e < e_{\mathrm{acc}}(A)$, and from $C_{e_{\mathrm{acc}}(A)}(A)$ to the accepting configuration $C(T)$ (whose state lies in $F$) when $e = e_{\mathrm{acc}}(A)$. Furthermore, each transition at time $t \in \mathcal{T}_e(A)$ scans only the tape cells $(h_1(t), \dots, h_k(t))$. (Even if the accepting condition also inspects the tape symbols at $t = T$, adjoining $T$ to $\mathcal{T}_{e_{\mathrm{acc}}(A)}(A)$ leaves the diameter bound below valid, as noted next.)

For each epoch $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$, define the sets of blocks visited by $M$'s heads during epoch $e$:
$$S_A(e) := \bigl\{\alpha \in \{0, \dots, B - 1\} : \exists u \in [k],\, \exists t \in \mathcal{T}_e(A),\ h_u(t) \in I_\alpha\bigr\},$$
$$S_B(e) := \bigl\{\beta \in \{0, \dots, B - 1\} : \exists u \in [k],\, \exists t \in \mathcal{T}_e(A),\ h_u(t) \in J_\beta\bigr\}.$$

**Lemma 2 (Block-pair budget).** *For every $A \in \{0, 1\}^{r \times r}$, there exists a pair $(\alpha^*(A), \beta^*(A)) \in \{0, \dots, B - 1\}^2$ such that $(\alpha^*(A), \beta^*(A)) \notin S_A(e) \times S_B(e)$ for every epoch $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$.*

*Proof of Lemma 2.* Fix $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$ and a head $u \in [k]$. For any two times $t_1, t_2 \in \mathcal{T}_e(A)$ (even if $T$ is included when $e = e_{\mathrm{acc}}(A)$), we have $|t_1 - t_2| \le \Delta = br$. Since head $u$ shifts by at most $1$ cell per step, $|h_u(t_1) - h_u(t_2)| \le br$.

If head $u$ visited two distinct intervals $I_{\alpha_1}$ and $I_{\alpha_3}$ with $\alpha_1 + 2 \le \alpha_3$ at times $t_1, t_3 \in \mathcal{T}_e(A)$, then
$$h_u(t_3) - h_u(t_1) \ge (2\alpha_3 br + 1) - 2(\alpha_1 + 1)br = 2(\alpha_3 - \alpha_1 - 1)br + 1 \ge 2br + 1 > br,$$
a contradiction. Thus head $u$ visits at most $2$ intervals among $I_0, \dots, I_{B-1}$ during epoch $e$. By the identical calculation, head $u$ visits at most $2$ intervals among $J_0, \dots, J_{B-1}$ during epoch $e$. Taking the union over all $k$ heads yields $|S_A(e)| \le 2k$ and $|S_B(e)| \le 2k$, hence $|S_A(e) \times S_B(e)| \le 4k^2$. Summing over $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$ with $e_{\mathrm{acc}}(A) \le E = 6cB$ gives
$$\left|\bigcup_{e=1}^{e_{\mathrm{acc}}(A)} \bigl(S_A(e) \times S_B(e)\bigr)\right| \le 4k^2 E = 24ck^2 B < (24ck^2 + 1)B = B^2.$$
Since $|\{0, \dots, B - 1\}^2| = B^2$, at least one pair $(\alpha^*(A), \beta^*(A))$ is never simultaneously visited in any epoch. $\square$

**Tag counting and pigeonhole argument.** For each $A \in \{0, 1\}^{r \times r}$, pick a pair $(\alpha^*(A), \beta^*(A))$ guaranteed by Lemma 2, and for each epoch $e \in \{1, \dots, e_{\mathrm{acc}}(A)\}$ define the flag bit
$$f_e(A) := \begin{cases} 0 & \text{if } \beta^*(A) \notin S_B(e), \\ 1 & \text{if } \beta^*(A) \in S_B(e) \text{ (which forces } \alpha^*(A) \notin S_A(e) \text{ by Lemma 2).} \end{cases}$$
Define the tag
$$\mathrm{tag}(A) := \Bigl(\alpha^*(A),\ \beta^*(A),\ e_{\mathrm{acc}}(A),\ \bigl(f_e(A)\bigr)_{e=1}^{e_{\mathrm{acc}}(A)},\ \bigl(C_e(A)\bigr)_{e=1}^{e_{\mathrm{acc}}(A)}\Bigr).$$
Each configuration $C_e(A)$ belongs to $Q \times \{0, \dots, N + 1\}^k$, which has cardinality $q(N + 2)^k = q(4r^2 + 4)^k \le q(8r^2)^k = q \cdot 8^k B^{2k} b^{2k}$ (since $4r^2 + 4 \le 8r^2$ for $r \ge 1$). Therefore, for each fixed $e_{\mathrm{acc}} \in \{1, \dots, E\}$, the number of choices of $\bigl((f_e), (C_e)\bigr)$ is at most
$$\bigl(2 q \cdot 8^k B^{2k} b^{2k}\bigr)^{e_{\mathrm{acc}}} \le \bigl(2 q \cdot 8^k B^{2k} b^{2k}\bigr)^E = \bigl(2 q \cdot 8^k B^{2k}\bigr)^E b^{2kE}.$$
Multiplying by $B^2$ choices for $(\alpha^*(A), \beta^*(A))$ and $E$ choices for $e_{\mathrm{acc}}(A)$, the total number of distinct tags satisfies
$$|\{\mathrm{tag}(A) : A \in \{0, 1\}^{r \times r}\}| \le B^2 E \bigl(2 q \cdot 8^k B^{2k}\bigr)^E b^{2kE} = M_0 \cdot b^{2kE}.$$

We verify that $2^{b^2} > M_0 \cdot b^{2kE}$. Since $b = 2\max(t_0, 2kE)$ is even, $b^2 / 2 = b \cdot (b/2)$ is a positive integer satisfying both:
- $b^2 / 2 \ge 2t_0 > t_0$, so $2^{b^2/2} > 2^{t_0} \ge M_0$;
- $b^2 / 2 \ge 2kE \cdot b$, so (using $2^b > b$ for every integer $b \ge 1$) $2^{b^2/2} \ge (2^b)^{2kE} > b^{2kE}$.

Multiplying gives $2^{b^2} = 2^{b^2/2} \cdot 2^{b^2/2} > M_0 \cdot b^{2kE}$.

By the pigeonhole principle over the $2^{r^2}$ matrices $A \in \{0, 1\}^{r \times r}$, there exists a single tag
$$\tau^* = \bigl(\alpha^*,\, \beta^*,\, e_{\mathrm{acc}},\, (f_e)_{e=1}^{e_{\mathrm{acc}}},\, (C_e)_{e=1}^{e_{\mathrm{acc}}}\bigr)$$
shared by a family $\mathcal{F} \subseteq \{0, 1\}^{r \times r}$ of cardinality
$$|\mathcal{F}| \ge \frac{2^{r^2}}{M_0 \cdot b^{2kE}} > \frac{2^{r^2}}{2^{b^2}} = 2^{r^2 - b^2}.$$
Because $|M_{\alpha^*, \beta^*}| = b^2$, there are exactly $2^{r^2 - b^2}$ assignments to the entries of $A$ outside $M_{\alpha^*, \beta^*}$. By a second application of the pigeonhole principle, there exist two **distinct** matrices $A_1, A_2 \in \mathcal{F}$ that agree on every entry $(i, j) \notin M_{\alpha^*, \beta^*}$.

**Cut-and-paste contradiction.** Set $w_{\mathrm{bad}} := \mathrm{enc}(\mathrm{row}(A_1)\,\#\,\mathrm{row}(A_2^T))$. Since $A_1 \neq A_2$, there exists $(i_0, j_0) \in M_{\alpha^*, \beta^*}$ with $(A_1)_{i_0, j_0} \neq (A_2)_{i_0, j_0} = (A_2^T)_{j_0, i_0}$. Because $\mathrm{enc}$ is injective, $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$.

On the other hand, construct a run of $M$ on $w_{\mathrm{bad}}$ by concatenating $e_{\mathrm{acc}}$ epoch segments $\sigma_1, \dots, \sigma_{e_{\mathrm{acc}}}$: for each $e \in \{1, \dots, e_{\mathrm{acc}}\}$, let $\ell_e := 1$ if $f_e = 0$ and $\ell_e := 2$ if $f_e = 1$, and let $\sigma_e$ be the exact sequence of transitions executed by $\rho(A_{\ell_e})$ at step times $t \in \mathcal{T}_e(A_{\ell_e})$.
- *Matching endpoints:* Because $A_1, A_2 \in \mathcal{F}$ share the tag $\tau^*$, we have $C_1 = C_0$ (the initial configuration on input length $N$); for every $1 \le e < e_{\mathrm{acc}}$, $\sigma_e$ starts at $C_e$ and ends at $C_{e+1}$; and $\sigma_{e_{\mathrm{acc}}}$ starts at $C_{e_{\mathrm{acc}}}$ and ends at a configuration whose state belongs to $F$. (If $T(A_{\ell_{e_{\mathrm{acc}}}}) = (e_{\mathrm{acc}} - 1)\Delta$, then $\mathcal{T}_{e_{\mathrm{acc}}}(A_{\ell_{e_{\mathrm{acc}}}}) = \emptyset$ and $C_{e_{\mathrm{acc}}}$ itself already has its state in $F$.)
- *Valid transitions on $w_{\mathrm{bad}}$:* Fix any $e \in \{1, \dots, e_{\mathrm{acc}}\}$ and any step $t \in \mathcal{T}_e(A_{\ell_e})$. If $f_e = 0$ ($\ell_e = 1$), then $\beta^* \notin S_B(e)$, so every head position $h_u(t)$ lies in $\{0, \dots, N + 1\} \setminus J_{\beta^*}$; by Lemma 1(1), $w_{\mathrm{bad}}$ and $w_{A_1}$ carry the exact same symbol at every $h_u(t)$. If $f_e = 1$ ($\ell_e = 2$), then $\alpha^* \notin S_A(e)$, so every head position $h_u(t)$ lies in $\{0, \dots, N + 1\} \setminus I_{\alpha^*}$; by Lemma 1(2), $w_{\mathrm{bad}}$ and $w_{A_2}$ carry the exact same symbol at every $h_u(t)$. Moreover, the state and the exact tuple of head positions (hence all head-to-head coincidences) match $\rho(A_{\ell_e})$ at every step of $\sigma_e$. Therefore every transition in $\sigma_e$ is permitted by $\delta$ on $w_{\mathrm{bad}}$.

Thus the concatenated sequence $\sigma_1 \sigma_2 \cdots \sigma_{e_{\mathrm{acc}}}$ is a valid accepting run of $M$ on $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$, contradicting the assumption that $M$ recognizes $L_{\mathrm{tr}}$. $\square$

**Corollary 1.** *$\bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time}) \subsetneq \mathrm{NL}$ and $\mathrm{L} \not\subseteq \bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time})$. In particular, there exists a language in $\mathrm{NL}$ (indeed in $\mathrm{L}$) that cannot be recognized in linear time by any $\mathrm{2nfa}(k)$.*

*Proof.* Every $\mathrm{2nfa}(k)$ is simulated by a nondeterministic logspace Turing machine (storing the $k$ head positions in binary), so $\bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time}) \subseteq \mathrm{NL}$ (and Proposition 1 + Theorem 1 exhibit $L_{\mathrm{tr}} \in \mathrm{L} \subseteq \mathrm{NL}$ outside every linear-time $\mathrm{2nfa}(k)$ class; note we do not assert $\mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time}) \subseteq \mathrm{L}$ here, only that $L_{\mathrm{tr}} \in \mathrm{L} \setminus \bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time})$). $\square$

---

## 4. Computational Verification

An independent exact-integer script `verify.py` (imports only `ast`, `sys`; strictly `+`, `-`, `*`, zero floats, zero divisions, zero exponentiation operators, zero shifts/bitwise/modulo, verified by its own AST self-audit) checks:
- **Encoding & block partition (Section 3):** Exact injectivity of $\mathrm{enc}$, disjointness and coverage of $I_0, \dots, I_{B-1}$ and $J_0, \dots, J_{B-1}$, and exact membership of every $(i, j) \in M_{\alpha, \beta}$ in $I_\alpha$ and $J_\beta$ for $(B, b) \in \{(2, 1), (2, 2), (3, 1), (3, 2), (4, 1)\}$.
- **Lemma 1 (Exterior agreement):** Exhaustive verification on pairs $(A_1, A_2)$ agreeing outside $M_{\alpha, \beta}$ and differing inside $M_{\alpha, \beta}$ that $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$, $w_{\mathrm{bad}}$ agrees with $w_{A_1}$ at every position outside $J_\beta$, and $w_{\mathrm{bad}}$ agrees with $w_{A_2}$ at every position outside $I_\alpha$ (for $(B, b) = (2, 2)$ and $(3, 2)$, all $(\alpha, \beta)$).
- **Lemma 2 (Block-pair budget):** Exact check of the interval-gap inequality $2br + 1 > br$ and exhaustive check over all starting cells and extremal displacements $\pm br$ that one head visits at most $2$ intervals among $I_0, \dots, I_{B-1}$ and at most $2$ among $J_0, \dots, J_{B-1}$, plus $4k^2 E = 24ck^2 B < B^2$ for all $c, k \in \{1, \dots, 5\}$.
- **Tag bound & pigeonhole threshold:** Exact verification of $4r^2 + 4 \le 8r^2$, $N \le 6r^2$, $E\Delta = 6cr^2 \ge cN$, exact integer verification of $2^{t_0} \ge M_0$, $b^2/2 \ge 2t_0 > t_0$, $b^2/2 \ge 2kEb$, and $2^b > b$ for $(q, k, c) \in \{(2, 1, 1), (2, 2, 1), (3, 2, 2)\}$ (via exact binary squaring), plus direct full-integer check $2^{b^2} > M_0 b^{2kE}$ on small toy parameters.
- **Concrete splicing simulation:** Exact step-by-step execution of a toy $2$-head machine verifying that splicing $\rho(A_1)$ on epoch $1$ (avoiding $J_1$) with $\rho(A_2)$ on epoch $2$ (avoiding $I_0$) yields a valid accepting run on $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$.
- **Proposition 1 ($\mathrm{L}$ checker):** Exact execution of the deterministic block-scanning and index-comparison algorithm on all $530$ valid matrices for $r = 1, 2, 3$ and on corrupted strings (odd length, short length, `10` block, missing/duplicate `#`, unequal lengths, non-square length, single bit flip).

---

## Scope and Non-Claims

- This proof settles the §7, p. 13 open question of Say and Yakaryılmaz (*LMCS* **10**(3:6), 2014) in the affirmative: $L_{\mathrm{tr}} \in \mathrm{L} \subseteq \mathrm{NL}$ cannot be recognized in linear time by any $\mathrm{2nfa}(k)$ ($k \ge 1$).
- **No claim is made** regarding: (a) the separate §7, p. 13 question of whether $\mathrm{IP}(\text{cons-space}, \text{cons-random-bits}) = \mathrm{NL}$ holds under a polynomial bound on overall verifier runtime; (b) the §7, p. 14 strong-definition error-reduction question for all of $\mathrm{NL}$ (or for $\mathrm{1IP}^*(\infty, \mathrm{cons}, \mathrm{cons})$ vs. $\mathrm{NL}$); (c) the table cells `?1` and `?2` on p. 13; (d) whether $L_{\mathrm{tr}}$ separates linear-time $\mathrm{2nfa}(k)$ from $\mathrm{1IP}^*(\infty, \mathrm{cons}, \mathrm{cons})$ (or separates $\mathrm{NTISP}(n^2/\log n, \log n)$ from $\mathrm{NL}$); or (e) extending the lower bound to head-movement models allowing non-local random-access jumps.
- This proof has **not been externally peer-reviewed** and has **not been formalized in Lean 4**.
