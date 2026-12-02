# Proof: Strict Reversal Hierarchy for Asynchronous Two-Way Multi-Tape Automata

## 1. Main Results

Recall from `arXiv:1205.0178v1` (`automatic.tex`, Definition 1 & Definition 2 at `L258–310`) that a two-way $n$-tape automaton ($n \ge 2$) over alphabet $\Sigma$ has read-only input tapes flanked by $\lmk, \rmk \notin \Sigma$, starts at $(\lmk, \dots, \lmk)$ (`L283`), and is **$r$-reversal bounded** (`L298`) if in every run (accepting or not) no tape head inverts its nonzero motion direction ($+1 \leftrightarrow -1$) more than $r$ times. Let $\mathrm{DFA}(n,\infty,r)$ and $\mathrm{NFA}(n,\infty,r)$ denote the corresponding deterministic and nondeterministic language classes.

We settle the open reversal-hierarchy problem (`L755–760`) over the binary alphabet $\Sigma = \{0, 1\}$ for every tape count $n \ge 2$:

- **Theorem 1 (Standard two-way acceptance, matching `L843–845`).** *Under standard acceptance in $q \in F$ (e.g. with all heads at $\{\lmk, \rmk\}$ or arbitrary tape positions, as required for $L_\rho = \{\langle x, \mathrm{rev}(x)\rangle\} \in \mathrm{DFA}(n,\infty,1)$ at `L843–845`), both reversal hierarchies are strict at every step:*
  $$\mathrm{DFA}(n,\infty,r) \subsetneq \mathrm{DFA}(n,\infty,r+1) \quad\text{and}\quad \mathrm{NFA}(n,\infty,r) \subsetneq \mathrm{NFA}(n,\infty,r+1) \qquad (\forall\, n \ge 2,\; r \ge 0).$$
  *Explicitly, for every $m \ge 2$, the single binary language $L_m^{(n)}$ defined below belongs to $\mathrm{DFA}(n,\infty,m-1) \setminus \mathrm{NFA}(n,\infty,m-2)$.*

- **Theorem 2 (Strict $\rmk$-only acceptance phrasing, literal `L284`).** *If acceptance additionally requires every head to halt strictly on the right endmarker $\rmk$ (`L284`), then every accepting run uses an even number of reversals on every head; consequently, for all $n \ge 2$ and $k \ge 0$:*
  $$\mathrm{DFA}(n,\infty,2k) = \mathrm{DFA}(n,\infty,2k+1) \subsetneq \mathrm{DFA}(n,\infty,2k+2), \qquad \mathrm{NFA}(n,\infty,2k) = \mathrm{NFA}(n,\infty,2k+1) \subsetneq \mathrm{NFA}(n,\infty,2k+2),$$
  *with the strict inclusions witnessed by $L_{2k+3}^{(n)} \in \mathrm{DFA}(n,\infty,2k+2) \setminus \mathrm{NFA}(n,\infty,2k+1)$ (note `L845` cannot hold under literal `L284` because $L_\rho \notin \mathrm{NFA}(n,\infty,0)$).*

---

## 2. Witness Languages Over the Binary Alphabet $\Sigma = \{0, 1\}$

Define the block encoding $e : \{0, 1\}^* \to \{0, 1\}^*$ by
$$e(0) := 010, \qquad e(1) := 101, \qquad e(u_1 \cdots u_\ell) := e(u_1)\cdots e(u_\ell),$$
and use the delimiter $d := 111$.

**Lemma 1 (Palindrome and delimiter-free properties of $e$).**
1. *For every $x \in \{0, 1\}^*$, $e(x^R) = (e(x))^R$.*
2. *No string $e(x)$ contains $111$ as a contiguous substring.*

*Proof.* Since $e(0)^R = 010 = e(0)$ and $e(1)^R = 101 = e(1)$, $(e(u_1\cdots u_\ell))^R = e(u_\ell)^R \cdots e(u_1)^R = e(u_\ell \cdots u_1) = e(x^R)$. Moreover, every $e(b) \in \{010, 101\}$ has at most one leading $1$ and one trailing $1$ and no $11$ internally, so any concatenation of elements from $\{010, 101\}$ has maximal runs of $1$'s of length at most $2$, hence never contains $111$. $\square$

For each integer $m \ge 1$ and $n \ge 2$, define the binary $n$-word language
$$L_m^{(n)} := \left\{ \left\langle e(x_1) \, 111 \, e(x_2) \, 111 \, \cdots \, 111 \, e(x_m),\; e(x),\; \underbrace{\epsilon, \dots, \epsilon}_{n-2} \right\rangle \;\middle|\; x \in \{0, 1\}^+,\; x_j := \begin{cases} x & j \text{ odd},\\ x^R & j \text{ even} \end{cases} \right\}.$$

---

## 3. Upper Bound: $L_m^{(n)} \in \mathrm{DFA}(n,\infty,m-1)$

**Proposition 1.** *For every $m \ge 1$ and $n \ge 2$, there is a deterministic automaton $A_m \in \mathrm{DFA}(n,\infty,m-1)$ recognizing $L_m^{(n)}$ whose Head 1 makes $0$ reversals, Head 2 makes at most $m-1$ reversals, and Heads $3,\dots,n$ make $0$ reversals. When $m$ is odd, every accepting run ends with all $n$ heads on their right endmarkers $\rmk$.*

*Proof (Explicit finite-state construction).*
1. **Initialization ($0$ reversals):** From $\lmk^n$, $A_m$ moves all $n$ heads $+1$. On Tapes $3,\dots,n$, if any head sees a symbol other than $\rmk$, it halts in a rejecting sink; otherwise Heads $3,\dots,n$ remain stationary ($0$) on $\rmk$ for the rest of the computation. Head 2 must read $0$ or $1$ (not $\rmk$, enforcing $x \neq \epsilon$).
2. **Block $j$ matching ($j = 1, \dots, m$):**
   - For **odd $j$**, Head 1 moves $+1$ across $e(x_j)$ while Head 2 moves $+1$ across $e(x)$ in lockstep, using a finite-state phase counter $p \in \{0, 1, 2\}$ and codeword tracker $c \in \{010, 101\}$ to verify simultaneously that both heads read identical symbols forming valid codewords in $\{010, 101\}^+$. (Because $111$ never occurs in $e(x)$, a mismatch occurs at or before the end of $e(x)$ unless Tape 1's $e(x_j)$ ends at the exact step Head 2 lands on $\rmk$.)
   - For **even $j$**, Head 2 starts on $\rmk$ and first reverses direction ($-1$, reversal $j-1$) onto the last bit of $e(x)$; then Head 1 moves $+1$ across $e(x_j)$ while Head 2 moves $-1$ across $e(x)$ in lockstep, verifying symbol-by-symbol that Head 1's $3$-bit blocks in $\{010, 101\}$ match Head 2's reversed scan $(e(x))^R = e(x^R)$ until Head 2 lands on $\lmk$.
   - **Between blocks ($j < m$):** Once Head 2 reaches $\rmk$ (odd $j$) or $\lmk$ (even $j$) at $p = 0$, Head 1 moves $+1$ for three steps verifying the delimiter $111$ (while Head 2 remains stationary, $0$). If $j+1$ is odd ($j$ even), Head 2 steps $+1$ (reversal $j$) onto the first bit of $e(x)$ to start Block $j+1$.
   - **Acceptance ($j = m$):** After Block $m$ finishes ($p = 0$ and Head 2 on $\rmk$ for odd $m$, or $\lmk$ for even $m$), if Head 1 reads $\rmk$, $A_m$ accepts; otherwise it enters a rejecting sink.
3. **Reversal bound on all runs:** Any syntax or symbol mismatch transitions immediately to a stationary rejecting sink ($0$ movement). Thus on *every* run (accepting or not), Head 1 only uses $\{0, +1\}$ ($0$ reversals), Heads $3,\dots,n$ make $0$ reversals, and Head 2 changes nonzero direction only between Block $j$ and Block $j+1$ ($1 \le j \le m-1$), making at most $m-1$ reversals. When $m$ is odd, accepting ends with Head 1 on $\rmk$, Head 2 on $\rmk$, and Heads $3,\dots,n$ on $\rmk$. $\square$

*(Remark: Adding $x = \epsilon$ with empty-tape check $\langle 111^{m-1}, \epsilon, \dots, \epsilon \rangle$ works identically, and $x \in \{0,1\}^+$ already lies over $\{0,1\}$.)*

---

## 4. Lower Bound: $L_m^{(n)} \notin \mathrm{NFA}(n,\infty,m-2)$ for all $m \ge 2$

**Proposition 2.** *For every $m \ge 2$, $n \ge 2$, and every acceptance convention allowing $q \in F$ (whether endmarker-constrained or arbitrary), no $M \in \mathrm{NFA}(n,\infty,m-2)$ recognizes $L_m^{(n)}$.*

*Proof.* Suppose for contradiction that $M = \langle \{0,1\}, Q, \delta, q_0, F \rangle \in \mathrm{NFA}(n,\infty,m-2)$ recognizes $L_m^{(n)}$. Let $r := m - 2$.

Choose a sufficiently large integer $N$ (determined below as a function of $m$ and $|Q|$), and consider inputs of the form
$$w(x) := \left\langle e(x_1)\,111\,\cdots\,111\,e(x_m),\; e(x),\; \epsilon,\dots,\epsilon \right\rangle \in L_m^{(n)}$$
for strings $x \in \{0, 1\}^N$ (so $|e(x)| = 3N$, and Tape 1 has length $L_1 := 3mN + 3(m-1)$). Denote by $I_i := [a_i, b_i] \subseteq [1, L_1]$ the $3N$ tape positions of Block $i$ ($1 \le i \le m$) on Tape 1.

Fix any $x \in \{0, 1\}^N$ and an accepting run $\rho(x) = (\chi_0, \chi_1, \dots, \chi_T)$ of $M$ on $w(x)$, where $\chi_t = (q(t), p_1(t), p_2(t), p_3(t), \dots, p_n(t))$. Since Head 1 makes at most $r = m - 2$ reversals, $[0, T]$ partitions into $k_1 \le r + 1 = m - 1$ maximal time intervals $J_1, \dots, J_{k_1}$ on each of which $p_1(t)$ is monotone (non-decreasing or non-increasing). For each $c \in \{1,\dots,k_1\}$ and each block $i \in \{1,\dots,m\}$, the set
$$T_{c,i} := \{t \in J_c : p_1(t) \in I_i\}$$
is a single contiguous time interval $[t_{c,i}^{\mathrm{in}}, t_{c,i}^{\mathrm{out}}]$ (or empty).

Let $C(x) \subseteq \{0, 1, \dots, 3N + 1\}$ be the set of Tape 2 positions occupied by Head 2 at the entry and exit timestamps $t_{c,i}^{\mathrm{in}}, t_{c,i}^{\mathrm{out}}$ over all non-empty $T_{c,i}$, together with $0$ and $3N+1$. Then
$$|C(x)| \le 2 m (m - 1) + 2.$$
Decompose $[1, 3N] \setminus C(x)$ into open integer intervals (or rather maximal contiguous intervals of indices in $\{1,\dots,3N\}$ disjoint from $C(x)$). Since $|C(x)| \le 2m(m-1) + 2$, there is at least one contiguous sub-interval $S \subseteq \{1,\dots,3N\}$ disjoint from $C(x)$ of length
$$|S| \ge \left\lfloor \frac{3N - 2m(m-1)}{2m(m-1) + 1} \right\rfloor.$$
Snap $S$ to full $3$-bit codewords of $e$: there is a contiguous block of bit-indices $B^* = [L, R] \subseteq \{1, \dots, N\}$ of $x$ with
$$|B^*| \ge \left\lfloor \frac{|S| - 4}{3} \right\rfloor =: \ell(N) = \Omega\!\left(\frac{N}{m^2}\right)$$
such that the Tape 2 region $e(B^*) := [3L - 2, 3R]$ is completely disjoint from $C(x)$.

**Claim (A block missed during every visit to $e(B^*)$).** *There exists an index $i^* \in \{1,\dots,m\}$ such that at every step $t \in [0, T]$ with $p_2(t) \in e(B^*)$, we have $p_1(t) \notin I_{i^*}$.*

*Proof of Claim.* Because Head 2 makes at most $r = m - 2$ reversals, $[0, T]$ partitions into $s \le r + 1 = m - 1$ monotone intervals $P_1, \dots, P_s$ for $p_2(t)$. Since $e(B^*)$ is a contiguous interval on Tape 2, during each $P_a$ the set $\{t \in P_a : p_2(t) \in e(B^*)\}$ is a single contiguous time interval $U_a$ (possibly empty). Moreover, because $e(B^*) \cap C(x) = \emptyset$, no entry time $t_{c,i}^{\mathrm{in}}$ or exit time $t_{c,i}^{\mathrm{out}}$ can fall inside $U_a$! Since the blocks $I_1, \dots, I_m$ are pairwise disjoint, throughout each non-empty interval $U_a$ ($1 \le a \le s$), $p_1(t)$ either stays strictly outside $\bigcup_{i=1}^m I_i$ or stays inside a **single** block $I_{i_a}$. Since $s \le m - 1 < m$, by the Pigeonhole Principle there is at least one $i^* \in \{1,\dots,m\}$ such that $i^* \notin \{i_1, \dots, i_s\}$, proving the Claim. $\square$

Now merge the non-empty intervals $T_{c,i^*}$ into maximal contiguous visits $V_v := [t_v^{\mathrm{in}}, t_v^{\mathrm{out}}]$ ($1 \le v \le k$, with $k \le m - 1$) of $\{t \in [0, T] : p_1(t) \in I_{i^*}\}$. Since every endpoint $t_v^{\mathrm{in}}, t_v^{\mathrm{out}}$ is an endpoint of some $T_{c,i^*}$, we still have $p_2(t_v^{\mathrm{in}}), p_2(t_v^{\mathrm{out}}) \in C(x)$ and hence $p_2(t_v^{\mathrm{in}}), p_2(t_v^{\mathrm{out}}) \notin e(B^*)$. Let $t_v^{\mathrm{out}^*} := \min(t_v^{\mathrm{out}} + 1, T)$. Notice that if $t_v^{\mathrm{out}} < T$, then $p_1(t_v^{\mathrm{out}^*}) \notin I_{i^*}$ whereas $p_2(t_v^{\mathrm{out}}) \notin e(B^*)$ (so the exit transition $t_v^{\mathrm{out}} \to t_v^{\mathrm{out}} + 1$ reads Tape 2 outside $e(B^*)$); while if $t_v^{\mathrm{out}} = T$, then $p_1(t_v^{\mathrm{out}^*}) \in I_{i^*}$, uniquely distinguishing a run that halts inside $I_{i^*}$.

To factor out the dependence of $(i^*, L, R)$ on $x$, note that for **every** $x \in \{0, 1\}^N$ (setting $R(x) := L(x) + \ell - 1$ by truncating $B^*$ to length $\ell$), the accepting run $\rho(x)$ determines:
1. $i^*(x) \in \{1,\dots,m\}$,
2. $L(x) \in \{1,\dots,N\}$,
3. the string $x_{\mathrm{out}} \in \{0, 1\}^{N - \ell}$ of bits of $x$ outside $[L(x), R(x)]$,
4. the list of $k \le m - 1$ maximal contiguous visits $V_1, \dots, V_k$ of Head 1 to $I_{i^*(x)}$, and for each visit $v \in \{1,\dots,k\}$ both the entry configuration $\chi_{t_v^{\mathrm{in}}} = (q(t_v^{\mathrm{in}}), p_1(t_v^{\mathrm{in}}), \dots, p_n(t_v^{\mathrm{in}}))$ and the post-exit configuration $\chi_{t_v^{\mathrm{out}^*}} = (q(t_v^{\mathrm{out}^*}), p_1(t_v^{\mathrm{out}^*}), \dots, p_n(t_v^{\mathrm{out}^*}))$.

First group the $2^N$ strings $x \in \{0, 1\}^N$ by $(i^*(x), L(x))$ and then by the outside bits $x_{\mathrm{out}}$. By the Pigeonhole Principle, there exists a fixed triple $(i^*, L, R)$ (with $R - L + 1 = \ell$) achieved by at least $\frac{2^N}{m N}$ strings $x \in \{0,1\}^N$, and among those strings there exists a fixed outside assignment $z \in \{0, 1\}^{N - \ell}$ such that at least $\frac{2^N}{m N \cdot 2^{N-\ell}} = \frac{2^\ell}{m N}$ distinct inner strings $u \in \{0, 1\}^\ell$ (forming inputs $x(u)$ with $x(u)[L..R] = u$ and outside bits equal to $z$) share this exact $(i^*, L, R)$!

For each of these $\ge 2^\ell / (mN)$ strings $u$, the number of possible visit counts $k \in \{0,\dots,m-1\}$ and boundary configuration tuples across $\le 2(m-1)$ timestamps is at most
$$m \cdot \Big(|Q| \cdot (L_1 + 2) \cdot (3N + 2) \cdot 2^{n-2}\Big)^{2(m-1)}.$$
Since $\ell = \Omega(N / m^2)$ while the bound on $(mN) \cdot m \cdot (|Q| \cdot (L_1+2) \cdot (3N+2) \cdot 2^{n-2})^{2(m-1)}$ is polynomial in $N$ (for fixed $m, n, |Q|$), choosing $N$ sufficiently large ensures
$$\frac{2^\ell}{mN} > m \cdot \Big(|Q| \cdot (L_1 + 2) \cdot (3N + 2) \cdot 2^{n-2}\Big)^{2(m-1)}.$$
Hence there exist two **distinct** inner strings $u \neq u' \in \{0, 1\}^\ell$ whose accepting runs $\rho(x(u))$ and $\rho(x(u'))$ agree on $(i^*, L, R)$, $z$, $k$, and all $2k$ configurations $\chi_{t_v^{\mathrm{in}}}$ and $\chi_{t_v^{\mathrm{out}^*}}$ of Head 1's maximal visits to $I_{i^*}$.

Now construct the hybrid input $\tilde{w}$ identical to $w(x(u))$ except that Block $i^*$ on Tape 1 is replaced by $e(x(u')_{i^*})$ (where $x(u')_{i^*} = x(u')$ if $i^*$ is odd, $x(u')^R$ if $i^*$ is even). Note:
- Because $u \neq u'$, Block $i^*$ differs from $e(x(u))$ (or $e(x(u)^R)$) inside $[L, R]$, so $\tilde{w} \notin L_m^{(n)}$.
- Yet splicing the segments $[t_v^{\mathrm{in}}, t_v^{\mathrm{out}^*}]$ of $\rho(x(u'))$ (including each exit transition $t_v^{\mathrm{out}} \to t_v^{\mathrm{out}} + 1$ when $t_v^{\mathrm{out}} < T$, during all of which $p_1(t) \in I_{i^*}$ and **Head 2 never enters $e(B^*)$**, so Tape 2 only exposes the shared outside bits $z$; and halting in $q(T) \in F$ inside visit $v$ if $p_1(t_v^{\mathrm{out}^*}) \in I_{i^*}$) into the complementary segments of $\rho(x(u))$ (during which Head 1 stays strictly outside $I_{i^*}$, so Tape 1 only exposes the shared blocks of $x(u)$, and each entry transition $t_v^{\mathrm{in}} - 1 \to t_v^{\mathrm{in}}$ reads $\mathrm{Tape}_1[p_1(t_v^{\mathrm{in}}-1)]$ outside $I_{i^*}$) yields a valid accepting run of $M$ on $\tilde{w}$ (preserving all transitions, end-configurations, and state $q(T) \in F$!).
This contradicts $L(M) = L_m^{(n)}$, completing the proof of Proposition 2. $\square$

---

## 5. Proof of Theorems 1 and 2

- **Theorem 1:** Under standard acceptance ($q \in F$ at $\{\lmk, \rmk\}$ or any position), Proposition 1 and Proposition 2 with $m := r + 2$ give $L_{r+2}^{(n)} \in \mathrm{DFA}(n,\infty,r+1) \setminus \mathrm{NFA}(n,\infty,r)$ for all $n \ge 2, r \ge 0$. Since $\mathrm{DFA}(n,\infty,r) \subseteq \mathrm{NFA}(n,\infty,r)$ and $\mathrm{DFA}(n,\infty,r+1) \subseteq \mathrm{NFA}(n,\infty,r+1)$, both $\mathrm{DFA}(n,\infty,r) \subsetneq \mathrm{DFA}(n,\infty,r+1)$ and $\mathrm{NFA}(n,\infty,r) \subsetneq \mathrm{NFA}(n,\infty,r+1)$ follow immediately.
- **Theorem 2:** Under literal `L284` ($\rmk$-only acceptance), any head starts at position $0$ ($\lmk$) and must end at position $|w_k| + 1 \ge 1$ ($\rmk$). Thus its first nonzero move must be $+1$ and its last nonzero move must be $+1$, so every accepting run performs an **even** number of direction inversions ($+1 \leftrightarrow -1$) on every head. Given any $A \in \mathrm{DFA}(n,\infty,2k+1)$ or $\mathrm{NFA}(n,\infty,2k+1)$, augmenting its state with each head's last nonzero direction and reversal count mod-capped at $2k+1$, and transitioning to a stationary rejecting sink whenever a head would make its $(2k+1)$-st reversal (since it can never make a $(2k+2)$-nd reversal to reach $\rmk$), yields an equivalent machine in $\mathrm{DFA}(n,\infty,2k)$ or $\mathrm{NFA}(n,\infty,2k)$. Thus $\mathrm{DFA}(n,\infty,2k) = \mathrm{DFA}(n,\infty,2k+1)$ and $\mathrm{NFA}(n,\infty,2k) = \mathrm{NFA}(n,\infty,2k+1)$, while Propositions 1 and 2 at $m := 2k + 3$ (odd, so $A_m$ halts on $\rmk^n$) yield $L_{2k+3}^{(n)} \in \mathrm{DFA}(n,\infty,2k+2) \setminus \mathrm{NFA}(n,\infty,2k+1)$. $\blacksquare$
