# Proof: $\mathrm{RNDT}_n$ Is Not Closed Under Generalization

**Target:** Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex` Section 5.2.5, L1063; Table 1, L1235).

---

## 1. Statement of Results

Let $\Sigma$ be any finite alphabet, and let $\mathrm{RNDT}_n = \mathrm{NFA}(n, \infty, \mathrm{rb}(\infty))$ (`automatic.tex` L307, L1014) denote the class of $n$-word languages accepted by asynchronous nondeterministic $n$-tape automata with finitely many simultaneous rewinds (`L301–303`, `L694–696`). For $W \subseteq (\Sigma^*)^n$ and $k \in \{1, \dots, n\}$, generalization $\forall_k W \subseteq (\Sigma^*)^{n-1}$ is defined in `L226–237` by
$$\forall_k W = \left\{ \langle y_1, \dots, y_{n-1} \rangle \in (\Sigma^*)^{n-1} \;\middle|\; \forall y \in \Sigma^*:\; \langle y_1, \dots, y_{k-1}, y, y_k, \dots, y_{n-1} \rangle \in W \right\}.$$

**Theorem 1 (Non-Closure for Every Non-Unary Alphabet and Every $n \ge 2$).**
Let $\Sigma$ be any alphabet with $|\Sigma| \ge 2$. For every $n \ge 2$ and every coordinate $k \in \{1, \dots, n\}$, the class $\mathrm{RNDT}_n$ is **not closed under generalization $\forall_k$** (i.e., there exists $W \in \mathrm{RNDT}_n$ such that $\forall_k W \notin \mathrm{RNDT}_{n-1}$). More specifically:
- For $n = 2$, $W = \overline{L_{m,m}^{\mathrm{bin}}} \in \mathrm{RDT}_2 \subseteq \mathrm{RNDT}_2$ satisfies $\forall_k W \notin \mathrm{REG} = \mathrm{RNDT}_1$.
- For every $n \ge 3$ and every $k \in \{1, \dots, n\}$, there exists an explicit language $W_{n,k} \in \mathrm{DT}_n = \mathrm{DFA}(n, \infty, 0) \subseteq \mathrm{RDT}_n \subseteq \mathrm{RNDT}_n$ (deterministic, one-way, $0$ rewinds, $0$ reversals) such that
$$\forall_k W_{n,k} \notin \bigcup_{r \ge 0} \mathrm{NFA}(n-1, \infty, r) \supseteq \mathrm{RNDT}_{n-1}.$$

Thus the `?` entry in `Table~\ref{tab:closure}` (`L1235`), column **nar** ($\mathrm{RNDT}_n$), row $\forall$, is **N** (`not closed`).

**Remark (Unary Alphabet Boundary $|\Sigma| = 1$).**
If $|\Sigma| = 1$, Chan (1980, Theorem 4.1; `1205.0178 L711`) proves $\mathrm{RNDT}_n = \mathrm{NDT}_n$ coincides with the semilinear (Presburger-definable) subsets of $\mathbb{N}^n$, which are closed under $\neg$, $\exists$, and hence $\forall_k$. Throughout Section 5.1.3 and Section 5.2 of `1205.0178`, non-closure and separation results are studied over alphabets of size $|\Sigma| \ge 2$ (`L758`, `L774–1059`).

---

## 2. The Case $n = 2$

Pick two distinct symbols $0, 1 \in \Sigma$ and define the binary variant of `L826`:
$$L_{m,m}^{\mathrm{bin}} = \{ \langle 0^m 1 0^m,\, 0^m 1 0^m \rangle \mid m \in \mathbb{N} \} \subseteq (\Sigma^*)^2.$$
A deterministic $1$-rewind automaton in $\mathrm{RDT}_2$ verifies on pass $0$ that both tapes match $0^* 1 0^*$ and are identical, rewinds to $\rhd$, and verifies on pass $1$ that the $0$-prefix before $1$ on tape $1$ has the same length as the $0$-suffix after $1$ on tape $2$ (`L829`). Since $\mathrm{RDT}_2$ is closed under complement (`L972`),
$$W = \overline{L_{m,m}^{\mathrm{bin}}} = (\Sigma^*)^2 \setminus L_{m,m}^{\mathrm{bin}} \in \mathrm{RDT}_2 \subseteq \mathrm{RNDT}_2.$$
For $k \in \{1, 2\}$,
$$\forall_k W = \overline{\exists_k L_{m,m}^{\mathrm{bin}}} = \Sigma^* \setminus \{ 0^m 1 0^m \mid m \in \mathbb{N} \}.$$
If $\forall_k W \in \mathrm{RNDT}_1 = \mathrm{REG}$, then by complement closure of regular languages we would have $\{0^m 1 0^m \mid m \in \mathbb{N}\} \in \mathrm{REG}$, a contradiction by the pumping lemma. $\square$

---

## 3. Binary Encoding and Witness Lifting into $\mathrm{DT}_n$ ($n \ge 3$)

Fix two distinct symbols $0, 1 \in \Sigma$. Define the injective block morphism $h: \{0, 1, \#\}^* \to \{0, 1\}^* \subseteq \Sigma^*$ by
$$h(0) = 00,\qquad h(1) = 01,\qquad h(\#) = 11.$$
Notice that the $2$-bit block `10` never occurs in the image of $h$. Let $\mathcal{F} = (\{0,1\}^+ \#)^* \{0,1\}^+$ be the set of well-formed nonempty `#`-delimited block lists, and let
$$\mathcal{F}^{\mathrm{bin}} = h(\mathcal{F}) = \big(\{00, 01\}^+ \, 11\big)^* \{00, 01\}^+ \subseteq \Sigma^*$$
be its binary encoding, which is a regular language over $\Sigma$.

Define the two-tape non-disjointness language $L_{\exists=}^{\mathrm{bin}}$ and its well-formed complement (set disjointness) $L_{\forall\neq}^{\mathrm{bin}}$ inside $(\Sigma^*)^2$:
$$L_{\exists=}^{\mathrm{bin}} = \left\{ \langle h(u_1 \# \cdots \# u_M),\, h(v_1 \# \cdots \# v_N) \rangle \;\middle|\; M, N \ge 1,\; u_i, v_j \in \{0,1\}^+,\; \exists i \in [M],\, j \in [N]:\; u_i = v_j \right\},$$
$$L_{\forall\neq}^{\mathrm{bin}} = \left(\mathcal{F}^{\mathrm{bin}} \times \mathcal{F}^{\mathrm{bin}}\right) \setminus L_{\exists=}^{\mathrm{bin}} = \left\{ \langle h(u_1 \# \cdots \# u_M),\, h(v_1 \# \cdots \# v_N) \rangle \;\middle|\; M, N \ge 1,\; u_i, v_j \in \{0,1\}^+,\; \forall i, j:\; u_i \neq v_j \right\}.$$

### Lemma 1 (Explicit $\mathrm{DT}_3$ Witness Lifting)
There exists a **total, deterministic, one-way** $3$-tape automaton $D \in \mathrm{DT}_3 = \mathrm{DFA}(3, \infty, 0)$ over $\Sigma$ (terminating on all inputs at $(\lhd, \lhd, \lhd)$ in either accepting state $q_{\mathrm{acc}}$ or rejecting state $q_{\mathrm{rej}}$, satisfying `L284`) such that
$$\exists_1 \mathcal{L}(D) = L_{\exists=}^{\mathrm{bin}}.$$

*Proof.* On input $\langle w, x, y \rangle \in (\Sigma^*)^3$, $D$ first takes one deterministic step $(+1, +1, +1)$ off $(\rhd, \rhd, \rhd)$ to cell $1$ of each tape (if any tape is $\varepsilon$ or ends prematurely, it jumps to `REJ_SCAN`), and then operates deterministically with $d_1, d_2, d_3 \in \{0, +1\}$ as follows:
1. *(Check witness prefix $0^{i-1} 1$ and skip $i-1$ blocks of $x$):* While head $1$ reads `0` on $w$, pause head $1$ and advance head $2$ over one valid non-empty encoded block $\{00, 01\}^+$ followed by `11`, then advance head $1$ by $1$ cell. When head $1$ reads `1`, advance head $1$ by $1$ cell and enter Phase 2. Any other symbol on $w$ (including $\lhd$ or any symbol in $\Sigma \setminus \{0,1\}$) or invalid $h$-block / premature $\lhd$ on $x$ sends $D$ to `REJ_SCAN`, which advances all heads rightward to $(\lhd, \lhd, \lhd)$ and halts in $q_{\mathrm{rej}}$.
2. *(Check witness suffix $0^{j-1} 1$ and skip $j-1$ blocks of $y$):* Repeat the identical loop on head $1$ and head $3$ ($y$). After the second `1` on $w$, verify head $1$ is immediately on $\lhd$ (`w = 0^{i-1} 1 0^{j-1} 1`); otherwise go to `REJ_SCAN`.
3. *(Synchronously compare $u_i$ and $v_j$):* With head $1$ parked on $\lhd$, advance heads $2$ and $3$ synchronously in $2$-bit steps, verifying that they read identical valid pairs in $\{00, 01\}^+$ (at least one pair) until both simultaneously reach block boundaries (`11` or $\lhd$).
4. *(Validate remaining tails of $x$ and $y$):* For whichever of $x, y$ (one or both) saw `11` rather than $\lhd$, advance its head through the rest of the tape verifying membership in $\mathcal{F}^{\mathrm{bin}}$ (each remaining block is $\{00, 01\}^+$, with no `10`, no empty block, and no trailing `11` before $\lhd$). Once all three heads reach $(\lhd, \lhd, \lhd)$, accept in $q_{\mathrm{acc}}$.

By construction, $D$ is deterministic, one-way ($0$ reversals, $0$ rewinds), and total, and $\langle w, x, y \rangle \in \mathcal{L}(D)$ if and only if $x, y \in \mathcal{F}^{\mathrm{bin}}$ represent $u_1 \# \cdots \# u_M$ and $v_1 \# \cdots \# v_N$ with $w = 0^{i-1} 1 0^{j-1} 1$ ($1 \le i \le M$, $1 \le j \le N$) and $u_i = v_j$. Projecting out coordinate $1$ yields $\exists_1 \mathcal{L}(D) = L_{\exists=}^{\mathrm{bin}}$ (using only witness words $w \in \{0,1\}^* \subseteq \Sigma^*$, with zero alphabet extension). $\square$

### Corollary 2 (Padding to Any $n \ge 3$ and Coordinate $k$)
Given $n \ge 3$ and $k \in \{1, \dots, n\}$, pick distinct coordinates $p, q \in \{1, \dots, n\} \setminus \{k\}$, let $\widetilde{L}_{n,k} \subseteq (\Sigma^*)^n$ consist of all $n$-tuples whose $(k, p, q)$ projection lies in $\mathcal{L}(D)$ and whose remaining $n - 3$ coordinates equal $\varepsilon$ (checked in $\mathrm{DT}_n$ on $\rhd \lhd$), and set
$$W_{n,k} = \overline{\widetilde{L}_{n,k}} = (\Sigma^*)^n \setminus \widetilde{L}_{n,k} \in \mathrm{DT}_n \subseteq \mathrm{RDT}_n \subseteq \mathrm{RNDT}_n.$$
Let $\Pi_{n-1} \in \mathrm{DT}_{n-1} \subseteq \mathrm{RNDT}_{n-1}$ enforce $\mathcal{F}^{\mathrm{bin}}$ on the two coordinates corresponding to $(p, q)$ and $\varepsilon$ on the other $n-3$ coordinates. Because $\mathrm{RNDT}_{n-1}$ is closed under intersection (`L1016`), if $\forall_k W_{n,k} \in \mathrm{RNDT}_{n-1}$, then $(\forall_k W_{n,k}) \cap \Pi_{n-1} \in \mathrm{RNDT}_{n-1}$, and hardwiring the $n - 3$ empty $\rhd\lhd$ coordinates into finite control yields an automaton in $\mathrm{RNDT}_2$ recognizing $L_{\forall\neq}^{\mathrm{bin}}$. More generally, if $\forall_k W_{n,k} \in \mathrm{NFA}(n-1, \infty, r)$ for some $r \ge 0$ via machine $M$, running an initial deterministic one-way pass on the two input tapes to verify $\mathcal{F}^{\mathrm{bin}} \times \mathcal{F}^{\mathrm{bin}}$, rewinding both heads once back to $(\rhd, \rhd)$ (`2` reversals), and then simulating $M$ with the $n-3$ remaining tapes hardwired to $\rhd\lhd$ produces an automaton in $\mathrm{NFA}(2, \infty, r + 2)$ recognizing $L_{\forall\neq}^{\mathrm{bin}}$. $\square$

---

## 4. Unconditional Lower Bound: $L_{\forall\neq}^{\mathrm{bin}} \notin \bigcup_{r \ge 0} \mathrm{NFA}(2, \infty, r)$

We prove that no reversal-bounded (and hence no rewind-bounded) nondeterministic $2$-tape automaton can recognize $L_{\forall\neq}^{\mathrm{bin}}$.

Suppose for contradiction that some $A = \langle \Sigma, Q, \delta, q_0, F \rangle \in \mathrm{NFA}(2, \infty, r)$ recognizes $L_{\forall\neq}^{\mathrm{bin}}$ (`L298`). Let $K = 4r + 3$, set $m = K^2 = (4r + 3)^2$, and choose a universe size $b \ge 2$ large enough that
$$\frac{2^b}{m} > \big((|Q| + 1)(L_{\mathrm{tape}} + 3)\big)^{8r + 4}, \qquad \text{where } L_{\mathrm{tape}} = m b (2w + 2) - 2,\; w = \lceil \log_2 m \rceil + \lceil \log_2(b + 1) \rceil + 2.$$
(Here $\lceil \log_2(b+1) \rceil = \lfloor \log_2 b \rfloor + 1$ bits encode $1$-indexed $t \in \{1,\dots,b\}$, and $L_{\mathrm{tape}} < m b (2w + 2) = O(m b \log(mb))$, so the right-hand side grows as $b^{O(r)}$ while the left-hand side grows as $\Omega(2^b)$.)

### 4.1 Fixed-Length Transpose-Bucket Encoding
Let $\pi: \{0, \dots, m-1\} \to \{0, \dots, m-1\}$ be the $K \times K$ transpose permutation
$$\pi(aK + b_0) = b_0 K + a \qquad (0 \le a, b_0 < K).$$
For any $m$-tuple of subsets $\vec{S} = (S_0, \dots, S_{m-1}) \in (\mathcal{P}(\{1,\dots,b\}))^m$:
- On **tape 1**, bucket $i \in \{0, \dots, m-1\}$ (in order $i = 0, 1, \dots, m-1$) lists $b$ blocks: for $t = 1, \dots, b$, the $(i,t)$-th block is $\mathrm{bin}_m(i)\,\mathrm{bin}_b(t)\,01$ if $t \in S_i$, and $\mathrm{bin}_m(i)\,\mathrm{bin}_b(t)\,00$ if $t \notin S_i$ (all blocks `h`-encoded and separated by `11`).
- On **tape 2**, bucket $j \in \{0, \dots, m-1\}$ (in order $j = 0, 1, \dots, m-1$) encodes $T_i = \overline{S_i} = \{1,\dots,b\} \setminus S_i$ for $i = \pi^{-1}(j) = \pi(j)$: for $t = 1, \dots, b$, block $(\pi(j), t)$ is $\mathrm{bin}_m(\pi(j))\,\mathrm{bin}_b(t)\,01$ if $t \in T_{\pi(j)}$, and $\mathrm{bin}_m(\pi(j))\,\mathrm{bin}_b(t)\,10$ if $t \notin T_{\pi(j)}$ (all blocks `h`-encoded and separated by `11`).

Observe two critical properties of this encoding:
1. Every bucket on both tapes has identical bit-length, so every input $(x(\vec{S}), y(\vec{T}))$ has the exact same tape lengths $L_{\mathrm{tape}}$ and identical bucket interval boundaries $I_i^{(1)}$ ($0 \le i < m$) on tape 1 and $I_j^{(2)}$ ($0 \le j < m$) on tape 2.
2. Since `00`, `01`, and `10` only agree on `01 = 01` and distinct tags `(i, t)` never match, $(x(\vec{S}), y(\vec{T})) \in L_{\forall\neq}^{\mathrm{bin}}$ if and only if $S_i \cap T_i = \emptyset$ for every $i \in \{0, \dots, m-1\}$. In particular, for all $\vec{S}$, $(x(\vec{S}), y(\overline{\vec{S}})) \in L_{\forall\neq}^{\mathrm{bin}}$ is accepted by $A$.

### 4.2 Transpose-Grid Lemma
**Lemma 2.** *Every accepting run $\rho$ of $A \in \mathrm{NFA}(2, \infty, r)$ on $(x(\vec{S}), y(\overline{\vec{S}}))$ leaves at least one index $i^* \in \{0, \dots, m-1\}$ such that Head 1 never occupies $I_{i^*}^{(1)}$ at the same step that Head 2 occupies $I_{\pi(i^*)}^{(2)}$.*

*Proof.* Since each head reverses direction at most $r$ times (`L298`), partitioning $\rho$ at direction-reversal steps of either head yields at most $r + r + 1 = 2r + 1$ epochs during each of which Head 1 moves monotonically (non-decreasing or non-increasing) and Head 2 moves monotonically. Consider one epoch $e$ and write $i = aK + b_0$ ($\pi(i) = b_0 K + a$).
- If both heads move monotonically in the same direction (both non-decreasing or both non-increasing), then along any simultaneously visited pairs $(i_1, \pi(i_1))$ followed by $(i_2, \pi(i_2))$ with $i_1 \neq i_2$, both $i$ and $\pi(i)$ move monotonically together: either $a_1 \le a_2$ and $b_{0,1} \le b_{0,2}$ strictly increasing $a + b_0 \in \{0, \dots, 2K-2\}$, or both reverse strictly decreasing $a + b_0$. Thus at most $2K - 1$ pairs $(i, \pi(i))$ are visited simultaneously in epoch $e$.
- If the heads move monotonically in opposite directions, then $a$ and $b_0$ move monotonically in opposite senses, strictly changing $a - b_0 \in \{-(K-1), \dots, K-1\}$, again visiting at most $2K - 1$ pairs $(i, \pi(i))$ in epoch $e$.

Across all $\le 2r + 1$ epochs, at most $(2r + 1)(2K - 1) = (2r + 1)(8r + 5) = 16r^2 + 18r + 5$ pairs $(i, \pi(i))$ are simultaneously visited. Since $m = K^2 = (4r + 3)^2 = 16r^2 + 24r + 9 > (2r + 1)(2K - 1)$, at least one $i^* \in \{0, \dots, m-1\}$ is never simultaneously visited. $\square$

### 4.3 Fooling-Set Contradiction
For each of the $2^{mb}$ tuples $\vec{S} \in (\mathcal{P}(\{1,\dots,b\}))^m$, fix an accepting run $\rho(\vec{S})$ of $A$ on $(x(\vec{S}), y(\overline{\vec{S}}))$ and pick a missed index $i^*(\vec{S})$ guaranteed by Lemma 2.
1. By the Pigeonhole Principle over $i^* \in \{0, \dots, m-1\}$, at least $2^{mb} / m$ tuples share the same missed index $i^*$.
2. Partitioning those tuples by the $2^{(m-1)b}$ outer coordinates $(S_j)_{j \neq i^*}$, by the Pigeonhole Principle there exists a fixed outer assignment $(S_j^*)_{j \neq i^*}$ and a subfamily $\mathcal{F}^* \subseteq \mathcal{P}(\{1,\dots,b\})$ of size $|\mathcal{F}^*| \ge \frac{2^{mb}/m}{2^{(m-1)b}} = \frac{2^b}{m}$ such that every $S \in \mathcal{F}^*$ (completed with $S_j^*$ for $j \neq i^*$) avoids simultaneous $(I_{i^*}^{(1)}, I_{\pi(i^*)}^{(2)})$ occupation in $\rho(\vec{S})$.

Now partition $\{t \in [0, T] : p_1(t) \in I_{i^*}^{(1)}\}$ into maximal contiguous visits $[t_v^{\mathrm{in}}, t_v^{\mathrm{out}}]$ ($1 \le v \le k$). In each of the $\le 2r + 1$ monotonic epochs, Head 1 can visit the contiguous interval $I_{i^*}^{(1)}$ at most once, so merging across epoch boundaries yields $k \le 2r + 1$ maximal contiguous visits (and throughout every step $t \in [t_v^{\mathrm{in}}, t_v^{\mathrm{out}}]$, $p_2(t) \notin I_{\pi(i^*)}^{(2)}$). Set $t_v^{\mathrm{out}^*} := \min(t_v^{\mathrm{out}} + 1, T)$ (so $p_1(t_v^{\mathrm{out}^*}) \notin I_{i^*}^{(1)}$ if $t_v^{\mathrm{out}} < T$, whereas $p_1(t_v^{\mathrm{out}^*}) \in I_{i^*}^{(1)}$ distinguishes halting inside $I_{i^*}^{(1)}$ at $t_v^{\mathrm{out}} = T$). For each visit $v \in \{1, \dots, k\}$, record the entry configuration $(q(t_v^{\mathrm{in}}), p_1(t_v^{\mathrm{in}}), p_2(t_v^{\mathrm{in}}))$ and post-exit configuration $(q(t_v^{\mathrm{out}^*}), p_1(t_v^{\mathrm{out}^*}), p_2(t_v^{\mathrm{out}^*}))$, where $q \in Q$ and $p_1, p_2 \in \{0, \dots, L_{\mathrm{tape}} + 1\}$. Since each maximal visit has at most $\big((|Q| + 1)(L_{\mathrm{tape}} + 2)^2\big)^2$ choices plus $1$ option for an unused slot (`< ((|Q| + 1)(L_{\mathrm{tape}} + 3))^4`), the total number of crossing transcripts $\vec{\tau}$ over all $\le 2r + 1$ visit slots is at most
$$\big((|Q| + 1)(L_{\mathrm{tape}} + 3)\big)^{8r + 4} < \frac{2^b}{m} \le |\mathcal{F}^*|.$$
By the Pigeonhole Principle, two distinct sets $S_1 \neq S_2$ in $\mathcal{F}^*$ share the exact same crossing transcript $\vec{\tau}$. Because all outer buckets $j \neq i^*$ hold identical strings $(S_j^*, \overline{S_j^*})$ and have identical lengths, and because $I_{i^*}^{(1)}$ and $I_{\pi(i^*)}^{(2)}$ are never visited simultaneously, splicing the segments $[t_v^{\mathrm{in}}, t_v^{\mathrm{out}^*}]$ of $\rho(S_2)$ (including each exit step $t_v^{\mathrm{out}} \to t_v^{\mathrm{out}} + 1$ when $t_v^{\mathrm{out}} < T$, during which $p_1(t) \in I_{i^*}^{(1)}$ and $p_2(t) \notin I_{\pi(i^*)}^{(2)}$, or halting inside $I_{i^*}^{(1)}$ if $p_1(t_v^{\mathrm{out}^*}) \in I_{i^*}^{(1)}$) into the complementary segments of $\rho(S_1)$ (during which $p_1(t) \notin I_{i^*}^{(1)}$, including every entry step $t_v^{\mathrm{in}} - 1 \to t_v^{\mathrm{in}}$) produces a valid accepting run of $A$ on $(x(S_2, S^*), y(\overline{S_1}, \overline{S^*}))$, and symmetrically produces an accepting run on $(x(S_1, S^*), y(\overline{S_2}, \overline{S^*}))$.

Hence both $(x(S_2, S^*), y(\overline{S_1}, \overline{S^*}))$ and $(x(S_1, S^*), y(\overline{S_2}, \overline{S^*}))$ belong to $L_{\forall\neq}^{\mathrm{bin}}$, which forces $S_2 \cap \overline{S_1} = \emptyset$ ($S_2 \subseteq S_1$) and $S_1 \cap \overline{S_2} = \emptyset$ ($S_1 \subseteq S_2$), contradicting $S_1 \neq S_2$.

Therefore $L_{\forall\neq}^{\mathrm{bin}} \notin \bigcup_{r \ge 0} \mathrm{NFA}(2, \infty, r) \supseteq \mathrm{RNDT}_2$. Combined with Corollary 2, $\mathrm{RNDT}_n$ is not closed under generalization $\forall_k$ for any $n \ge 2$ and any $k \in \{1, \dots, n\}$. $\blacksquare$
