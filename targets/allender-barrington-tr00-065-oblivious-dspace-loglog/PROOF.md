# Resolution of the Obliviousness Question for $\mathrm{DSPACE}(\log\log n)$ and Polylog-Width Branching Programs

## 0. Executive Summary

In *Uniform Circuits for Division: Consequences and Problems* (`ECCC TR00-065`, §5, Theorem 5.4, pp. 17–18; conference version `ECCC TR01-033` / CCC 2001, pp. 150–159, §6, Theorem 6.4; journal version Hesse–Allender–Barrington, *J. Comput. Syst. Sci.* **65**(4):695–716, 2002, §7, Theorem 7.1), Allender and Barrington proved that a language $A$ is accepted by `DLOGTIME`-uniform leveled branching programs of polynomial size and polylogarithmic width $O(\log^{O(1)} n)$ if and only if $A$ is $\mathrm{FO}$-reducible to a language accepted by an **oblivious** $\mathrm{DSPACE}(\log\log n)$ Turing machine (where $\mathrm{DSPACE}(s(n))$ denotes deterministic offline space with an $s(n)$-cell worktape delimited by endmarkers at the start of the computation). Immediately following Theorem 5.4, they posed the open question (`TR00-065`, p. 18; `HAB02`, §7, Theorem 7.1):

> *"We do not know if the restriction to oblivious machines is necessary. If the behavior of a machine's input head is allowed to depend on the input contents, then the machine potentially has access to the $\log n$ bits of memory contained in the input head position. This might allow an otherwise space-bounded machine to solve $\mathrm{L}$-complete problems. ... It is not clear whether a $\mathrm{DSPACE}(\log\log n)$ machine, for example, would be able to exploit the input position in the same way."*

**Main Result (Negative Resolution of the Obliviousness Question).** We prove that **the restriction to oblivious machines is not necessary**: every language accepted by an arbitrary (non-oblivious, possibly non-halting on rejected inputs) $\mathrm{DSPACE}(\log\log n)$ machine is directly accepted by a `DLOGTIME`-uniform **layer-oblivious** leveled Boolean branching program of polynomial size and polylogarithmic width. Combining this with a self-contained proof of closure under $\mathrm{FO}$-Turing reductions and the one-way oblivious composition machine yields the exact five-way collapse:

> **Theorem 1.1 (Main Theorem).** *The following five complexity classes coincide:*
> 1. $\mathsf{PLWBP}_{\mathrm{obliv}}$: *languages accepted by `DLOGTIME`-uniform layer-oblivious leveled Boolean branching programs of polynomial size and width $O(\log^{O(1)} n)$;*
> 2. $\mathsf{PLWBP}_{\mathrm{unif}}$: *languages accepted by `DLOGTIME`-uniform leveled Boolean branching programs of polynomial size and width $O(\log^{O(1)} n)$;*
> 3. $\mathrm{FO}_m(\mathrm{obliv\text{-}DSPACE}(\log\log n))$: *languages $\mathrm{FO}$-many-one reducible to a language accepted by a strictly oblivious (in fact, one-way) $\mathrm{DSPACE}(\log\log n)$ machine;*
> 4. $\mathrm{FO}_m(\mathrm{DSPACE}(\log\log n))$: *languages $\mathrm{FO}$-many-one reducible to a language accepted by an arbitrary (non-oblivious) $\mathrm{DSPACE}(\log\log n)$ machine;*
> 5. $\mathrm{FO}_T(\mathrm{DSPACE}(\log\log n))$: *languages $\mathrm{FO}$-Turing reducible ($\mathrm{FO}[<,+,\times,\mathrm{BIT}]$-definable with oracle quantifiers) to a language accepted by an arbitrary (non-oblivious) $\mathrm{DSPACE}(\log\log n)$ machine.*

**Core Technical Mechanism (Recursive $r$-ary Sweep Simulation).** On inputs of length $n$, a $\mathrm{DSPACE}(\log\log n)$ machine acts as a deterministic two-way finite automaton (2DFA) with $w = 2^{O(\log\log n)} = \log^{O(1)} n$ states. Naive binary divide-and-conquer over the input tape bounces up to $2w$ times across each midpoint, incurring quasipolynomial length $(2w)^{\log_2 n} = n^{\Theta(\log\log n)}$. The key observation is to increase the branching factor of the interval-decomposition tree from $2$ to $r = w = \log^{O(1)} n$ (rounded to a power of $2$), reducing the tree height to $H = \lceil \log_r(n + 2) \rceil = O(\log n / \log\log n)$. At each tree node, an oblivious schedule makes $K = 2rw$ sequential passes over its $r$ children ($M = Kr = 2r^2 w = 2r^3$ child calls), parking the simulated input head at one of the $r$ child boundaries along the unique active root-to-leaf path. Because the single simulated particle can be parked at only one ancestor depth at a time, the total width is additive across depths—$W = O(H r w) = O(w^2 \log n / \log w) = \log^{O(1)} n$—while the total length is $(O(r^3))^H = n^{3 + o(1)}$, strictly polynomial! Choosing $r = w^c$ further sharpens the length to $n^{2 + 1/c + o(1)}$ at width $O(w^{c+1}\log n / (c\log w))$, and the construction extends verbatim to every `DLOGTIME`-computable space bound $s(n) \in [\Omega(\log\log n), O(\log n)]$ (Theorem 3.1).

**Consequence for $\mathrm{L}$-Completeness (`TR00-065`, p. 18).** By $R$-ary path composition with $R = \Omega(\log n / \log\log n)$, we further show (Theorem 5.1) that
$$\mathrm{FO}_T\big(\mathrm{DSPACE}(\log\log n)\big) \;=\; \mathsf{PLWBP}_{\mathrm{obliv}} \;\subseteq\; \mathrm{DLOGTIME\text{-}uniform\ AC}\!\left[O\!\left(\frac{\log n}{\log\log n}\right)\right].$$
Hence a non-oblivious $\mathrm{DSPACE}(\log\log n)$ machine can solve an $\mathrm{L}$-complete problem (even up to $\mathrm{FO}$-Turing reductions) if and only if $\mathrm{L} = \mathsf{PLWBP}_{\mathrm{obliv}}$, which in particular would collapse $\mathrm{L}$ into `DLOGTIME`-uniform unbounded fan-in circuits of depth $O(\log n / \log\log n)$—improving Savitch's $O(\log n)$ depth bound for $\mathrm{L}$.

---

## 1. Preliminaries and Exact Definitions

Throughout, $\log$ denotes $\log_2$, $\mathbb{N} = \{0, 1, 2, \dots\}$, and $[m] := \{0, 1, \dots, m - 1\}$ for integer $m \ge 1$. All languages are over $\{0, 1\}^*$ (any fixed finite alphabet $\Sigma$ reduces to $\{0, 1\}$ via fixed-length binary encoding).

### 1.1 Endmarker-Delimited Space $\mathrm{DSPACE}(s(n))$ and Obliviousness

Following Allender–Barrington (`TR00-065`, §5, p. 15) and Hartmanis–Ranjan (1989):

- **Offline Turing machine with endmarker-delimited space:** A deterministic Turing machine $M$ has a read-only two-way input tape containing $\vdash x_1 x_2 \dots x_n \dashv$ in cells $0, 1, \dots, n, n+1$ (where $\vdash, \dashv \notin \{0, 1\}$ are the left and right input endmarkers) and $k_{\mathrm{tapes}} \ge 1$ two-way read-write worktapes. On any input $x \in \{0, 1\}^n$ of length $n$, each worktape is initialized to $\vdash_w \sqcup^{s(n)} \dashv_w$ ($s(n)$ blank cells delimited by worktape endmarkers $\vdash_w, \dashv_w$ that the worktape head cannot cross). Without loss of generality, $k_{\mathrm{tapes}} = 1$ (since $k_{\mathrm{tapes}}$ worktapes of length $s(n)$ over $\Gamma$ pack onto a single worktape of length $s(n)$ over $\Gamma^{k_{\mathrm{tapes}}}$, with the $k_{\mathrm{tapes}}$ worktape head positions tracked in $k_{\mathrm{tapes}} \lceil \log_2(s(n)+2) \rceil$ bits—or simply directly encoded into the internal configuration tuple in Section 3).
- **Acceptance without halting assumption:** $M$ starts in control state $q_0$ with its input head on cell $0$ ($\vdash$) and worktape head on cell $0$ ($\vdash_w$). $M$ has designated halting states $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$. $M$ *accepts* $x$ if its computation reaches $q_{\mathrm{acc}}$, and *rejects* $x$ if it reaches $q_{\mathrm{rej}}$, attempts to move its input head off the endmarkers (left from $0$ or right from $n+1$), or enters an infinite loop. Crucially, our simulation does **not** assume $M$ halts on rejected inputs.
- **Space bound $s(n)$:** As in `TR00-065` §5 and `HAB02` §7, $\mathrm{DSPACE}(\log\log n)$ denotes languages accepted by such machines with $s(n) = \max(1, c \lceil \log_2 \max(1, \lceil \log_2 n \rceil) \rceil)$ (or any `DLOGTIME`-computable function $s(n) = O(\log\log n)$, such as $\max(1, c \lfloor \log_2 \max(1, \lfloor \log_2 n \rfloor) \rfloor)$; note that $\lceil \log_2 \log_2 n \rceil = \lceil \log_2 \lceil \log_2 n \rceil \rceil$ and $\lfloor \log_2 \log_2 n \rfloor = \lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor$ for all $n \ge 2$ since $2^k < \log_2 n \iff 2^k < \lceil \log_2 n \rceil$ and $2^k \le \log_2 n \iff 2^k \le \lfloor \log_2 n \rfloor$ for every integer $k$). By standard tape-alphabet compression ($\Gamma \mapsto \Gamma^c$), $c \lceil \log_2 \max(1, \lceil \log_2 n \rceil) \rceil$ cells over $\Gamma$ are equivalent to $\lceil \log_2 \max(1, \lceil \log_2 n \rceil) \rceil$ cells over $\Gamma^c$.
- **Oblivious $\mathrm{DSPACE}(\log\log n)$:** A machine $M$ is *oblivious* if there exists a `DLOGTIME`-computable function $\mathrm{pos}(n, \tau)$ such that for every input $x \in \{0, 1\}^n$ and every step $\tau$, $M$'s input head scans cell $\mathrm{pos}(n, \tau)$ at step $\tau$ (and halts at the same step $T(n)$ on all $x \in \{0, 1\}^n$). $M$ is *one-way oblivious* if $\mathrm{pos}(n, \tau)$ is nondecreasing in $\tau$.

### 1.2 Leveled Branching Programs and `DLOGTIME`-Uniformity

Following `TR00-065` §5 (p. 17) and `HAB02` §2.2:

- A **deterministic leveled Boolean branching program** $P_n$ on $n$ input bits $x_1, \dots, x_n$ of **length** $L$ and **width** $W$ has vertex set $\{0, 1, \dots, L\} \times [W]$ partitioned into $L + 1$ columns $V_0, V_1, \dots, V_L$. Each non-sink vertex $(t, v)$ ($0 \le t < L$, $v \in [W]$) is labeled with an input index $p(t, v) \in \{1, \dots, n\}$ and has two outgoing edges $(t, v) \xrightarrow{0} (t + 1, \delta_0(t, v))$ and $(t, v) \xrightarrow{1} (t + 1, \delta_1(t, v))$. (An unconditional transition $v \mapsto u$ is represented by querying $x_1$ with $\delta_0(t, v) = \delta_1(t, v) = u$.) There is a designated start vertex $(0, v_{\mathrm{start}}) \in V_0$ and accepting set $F_n \subseteq [W]$ in column $V_L$; $P_n$ accepts $x \in \{0, 1\}^n$ iff the unique path from $(0, v_{\mathrm{start}})$ following edge labels $x_{p(t, v)}$ terminates in $\{L\} \times F_n$. Its **size** is $(L + 1) W$.
- $P_n$ is **layer-oblivious** if $p(t, v) = p(t)$ depends only on the column $t$ (all vertices in column $t$ query the same input bit $x_{p(t)}$).
- A family $\{P_n\}_{n \ge 1}$ of polynomial size ($L(n), W(n) \le n^{O(1)}$) is **`DLOGTIME`-uniform** if there is a deterministic random-access Turing machine that, given the binary representation of $n$ (equivalently, random access to $1^n$), column $t \in [L(n)]$, vertex $v \in [W(n)]$, and bit $b \in \{0, 1\}$ (each in binary, so total input length is $O(\log n)$), computes in deterministic time $O(\log n)$:
  1. the queried variable index $p(t, v) \in \{1, \dots, n\}$ (in binary),
  2. the target vertex $\delta_b(t, v) \in [W(n)]$ (in binary),
  3. the start vertex $v_{\mathrm{start}}$ and the predicate $v \in F_n$, and the binary encodings of $L(n)$ and $W(n)$.

*(Note: For any fixed finite prefix $n < n_0$, a family handles inputs of length $n < n_0$ by a finite lookup table of $O(1)$ size; hence all asymptotic constructions below need only be verified for $n \ge n_0$.)*

### 1.3 First-Order Reducibility ($\le_{\mathrm{FO}}^m$ and $\le_{\mathrm{FO}}^T$)

Following Immerman (1999) and `HAB02` §2.3 (pp. 6–7):

- The descriptive class $\mathrm{FO}$ consists of properties definable by first-order sentences over the ordered finite universe $[n] = \{0, 1, \dots, n - 1\}$ with numeric predicates $<, =, +, \times, \mathrm{BIT}$ and the unary input predicate $X(i)$ (true iff input bit $x_{i+1} = 1$).
- $A \le_{\mathrm{FO}}^m B$ ($\mathrm{FO}$ many-one reducibility): there is a polynomial $N(n) = n^{O(1)}$ (computable in `DLOGTIME` or $\mathrm{FO}$) and an $\mathrm{FO}$ formula defining the $q$-th bit of $f(x) \in \{0, 1\}^{N(|x|)}$ (with $q \in [N(n)]$ represented as a $k$-tuple over $[n]$) such that $x \in A \iff f(x) \in B$.
- $A \le_{\mathrm{FO}}^T B$ ($\mathrm{FO}$ Turing reducibility, i.e., $A \in \mathrm{FO}_T(B)$): $A$ is definable by a sentence of $\mathrm{FO}[<, +, \times, \mathrm{BIT}](B)$, which extends $\mathrm{FO}$ by generalized oracle quantifiers for $B$: given a formula $\psi(\vec{x}, \vec{y})$ with $\vec{y} = (y_1, \dots, y_k) \in [n]^k$ and a length tuple $\vec{z} = (z_1, \dots, z_k) \in [n]^k$ (or constant length $n^k$), the formula
  $$[B](\vec{z};\, \lambda \vec{y}.\, \psi(\vec{x}, \vec{y}))$$
  evaluates to true iff the binary string $u \in \{0, 1\}^m$ of length $m = \mathrm{val}_n(\vec{z}) := \sum_{i=1}^k z_i n^{k-i}$ whose $(p-1)$-th bit ($1 \le p \le m$, corresponding to the unique base-$n$ representation $\vec{y} \in [n]^k$ with $\mathrm{val}_n(\vec{y}) = p - 1$) equals the truth value of $\psi(\vec{x}, \vec{y})$ belongs to $B$. (Equivalently, `DLOGTIME`-uniform constant-depth polynomial-size $\mathrm{AC}^0$ circuits with oracle gates for $B$; see `HAB02`, §2.3, p. 7.)

---

## 2. Recursive $r$-ary Sweep Simulation of Arbitrary 2DFAs

We first isolate the pure automata-theoretic core: simulating an arbitrary (possibly looping) $w$-state 2DFA on inputs of length $n$ by an explicit power-of-2 bit-sliced layer-oblivious leveled Boolean branching program.

### 2.1 2DFA Model and Interval Exit Semantics

Fix an input length $n \ge 1$ and an integer $b \ge 3$, and set $w = r := 2^b$ (so $r = w \ge 8$). Let $A = ([w], \delta, q_0)$ be a deterministic 2DFA operating on the tape $\tau(x) = (\vdash, x_1, \dots, x_n, \dashv)$ of length $n + 2$ indexed by cells $p \in \{0, 1, \dots, n + 1\}$, where $\tau(x)_0 = \vdash$, $\tau(x)_p = x_p \in \{0, 1\}$ for $1 \le p \le n$, and $\tau(x)_{n+1} = \dashv$. Its transition function
$$\delta : [w] \times \{0, 1, \vdash, \dashv\} \longrightarrow \{\mathtt{ACC}, \mathtt{REJ}\} \cup \big([w] \times \{-1, 0, +1\}\big)$$
specifies at each step either halting (`ACC` or `REJ`) or transitioning to a new state $q' \in [w]$ while shifting the input head by $\Delta \in \{-1, 0, +1\}$. Starting from configuration $(0, q_0)$, $A$ accepts $x$ iff it reaches $\mathtt{ACC}$, and rejects $x$ if it reaches $\mathtt{REJ}$, steps off the tape ($p = 0, \Delta = -1$ or $p = n + 1, \Delta = +1$), or enters an infinite loop.

Set $m := \lceil \log_2(n + 2) \rceil$ and tree height
$$H := \left\lceil \frac{m}{b} \right\rceil \ge 1.$$
Then $r^H = 2^{b H} \ge 2^m \ge n + 2$. We pad the tape conceptually to indices $p \in \{0, 1, \dots, r^H - 1\}$; cells $p > n + 1$ are unreachable dummy cells.

For each depth $d \in \{0, 1, \dots, H\}$ and prefix $\alpha = (j_0, \dots, j_{d-1}) \in [r]^d$, define the base-$r$ integer $p(\alpha) := \sum_{u=0}^{d-1} j_u r^{d-1-u}$ (with $p(\varepsilon) = 0$ for $d = 0$) and the contiguous cell interval
$$I(d, \alpha) := \big[\, p_L(d, \alpha),\; p_R(d, \alpha) \,\big], \qquad p_L(d, \alpha) := p(\alpha) \cdot r^{H - d}, \quad p_R(d, \alpha) := (p(\alpha) + 1) \cdot r^{H - d} - 1.$$
For any cell $p \in I(d, \alpha)$ and state $q \in [w]$, define the **interval exit outcome**
$$\mathrm{Exit}_{I(d, \alpha)}(p, q) \in \{\mathtt{ACC}, \mathtt{REJ}\} \cup \big(\{\mathtt{L\_OUT}, \mathtt{R\_OUT}\} \times [w]\big)$$
as the result of executing $A$ starting from $(p, q)$ until the **first** step at which one of the following occurs:
- $p > n + 1$ (dummy cell), or $A$ halts in $\mathtt{REJ}$, or $A$ attempts to move left from $0$ or right from $n + 1$, or $A$ loops forever inside $I(d, \alpha)$: outcome $\mathtt{REJ}$;
- $A$ halts in $\mathtt{ACC}$ before leaving $I(d, \alpha)$: outcome $\mathtt{ACC}$;
- $A$ moves from $p_L(d, \alpha) \ge 1$ to $p_L(d, \alpha) - 1$ in state $q'$: outcome $(\mathtt{L\_OUT}, q')$;
- $A$ moves from $p_R(d, \alpha) \le n$ to $p_R(d, \alpha) + 1$ in state $q'$: outcome $(\mathtt{R\_OUT}, q')$.

Notice that for the root interval $I(0, \varepsilon) = [0, r^H - 1]$, since $p_L(0, \varepsilon) = 0$ and $p_R(0, \varepsilon) \ge n + 1$, $A$ can never exit $I(0, \varepsilon)$ to the left or right; therefore $\mathrm{Exit}_{I(0, \varepsilon)}(0, q_0) = \mathtt{ACC}$ if $A$ accepts $x$ and $\mathrm{Exit}_{I(0, \varepsilon)}(0, q_0) = \mathtt{REJ}$ otherwise.

### 2.2 Explicit Power-of-2 Bit-Sliced Branching Program Construction

Define the pass count, child-call count, and exact power-of-2 block lengths:
$$K := 2 r w = 2^{2b + 1}, \qquad M := K r = 2^{3b + 1}, \qquad B_{\mathrm{blk}} := 3b + 3, \qquad B_{\mathrm{leaf}} := b + 1.$$
Set $T_0 := 2^{B_{\mathrm{leaf}}} = 2w$, and for $h = 1, \dots, H$, set $T_h := 4M \cdot T_{h-1} = 2^{B_{\mathrm{blk}}} \cdot T_{h-1}$. Thus the total length of our leveled branching program $P_n$ is the exact power of $2$:
$$T_H \;=\; 2^{B_{\mathrm{tot}}}, \qquad B_{\mathrm{tot}} := B_{\mathrm{blk}} \cdot H + B_{\mathrm{leaf}} \;=\; (3b + 3) H + (b + 1).$$

**Pure Bit-Field State Space $\mathcal{S}$.** Let $h_{\mathrm{bits}} := \lceil \log_2(H + 1) \rceil$. Each vertex label $v \in [W_{\mathrm{bf}}]$ in a column is a fixed-width $(2b + h_{\mathrm{bits}} + 4)$-bit tuple
$$v = (\underbrace{\mathrm{kind}}_{3\text{ bits}},\; \underbrace{d}_{h_{\mathrm{bits}}\text{ bits}},\; \underbrace{\mathrm{slot}}_{b\text{ bits}},\; \underbrace{\mathrm{side}}_{1\text{ bit}},\; \underbrace{q}_{b\text{ bits}}),$$
so the total width is the exact power of $2$:
$$W_{\mathrm{bf}} \;=\; 2^{2b + h_{\mathrm{bits}} + 4} \;=\; 16 \cdot 2^{h_{\mathrm{bits}}} \cdot w^2 \;\le\; 32 (H + 1) w^2.$$
The semantically active states (using $\mathrm{side} \in \{0, 1\} \equiv \{\mathtt{L}, \mathtt{R}\}$) are:
- $\mathtt{ACC} := (0, 0, 0, 0, 0)$ and $\mathtt{REJ} := (1, 0, 0, 0, 0)$;
- $\mathtt{IN\_CELL}(q) := (2, 0, 0, 0, q)$ for $q \in [w]$;
- $\mathtt{IN}(d, \mathrm{side}, q) := (3, d, 0, \mathrm{side}, q)$ for $d \in \{0, \dots, H\}$, $\mathrm{side} \in \{\mathtt{L}, \mathtt{R}\}$, $q \in [w]$;
- $\mathtt{OUT}(d, \mathrm{side}, q) := (4, d, 0, \mathrm{side}, q)$ for $d \in \{0, \dots, H\}$, $\mathrm{side} \in \{\mathtt{L}, \mathtt{R}\}$, $q \in [w]$;
- $\mathtt{PARKED}(d, j, \mathrm{side}, q) := (5, d, j, \mathrm{side}, q)$ for $d \in \{0, \dots, H - 1\}$, $j \in [r]$, $\mathrm{side} \in \{\mathtt{L}, \mathtt{R}\}$, $q \in [w]$.

All unused bit-patterns in $[W_{\mathrm{bf}}]$ act as identity (they are unreachable from the start vertex). The start vertex is $(0, \mathtt{IN}(0, \mathtt{L}, q_0))$ and the unique accepting sink is $(T_H, \mathtt{ACC})$.

For convenience, define the embedding map $\mathrm{embed}_d$ from exit outcomes to $\mathcal{S}$ by
$$\mathrm{embed}_d(\mathtt{ACC}) = \mathtt{ACC}, \qquad \mathrm{embed}_d(\mathtt{REJ}) = \mathtt{REJ}, \qquad \mathrm{embed}_d(\mathtt{L\_OUT}, q) = \mathtt{OUT}(d, \mathtt{L}, q), \qquad \mathrm{embed}_d(\mathtt{R\_OUT}, q) = \mathtt{OUT}(d, \mathtt{R}, q).$$

**Bit-Slicing Column Decoder.** Write any column index $t \in [T_H]$ in binary as the concatenation of $H$ blocks of $B_{\mathrm{blk}} = 3b + 3$ bits followed by one leaf block of $B_{\mathrm{leaf}} = b + 1$ bits:
$$t \;=\; \big(a_0,\; a_1,\; \dots,\; a_{H-1},\; t_{\mathrm{leaf}}\big), \qquad a_d \in [4M], \quad t_{\mathrm{leaf}} \in [2w].$$
Let $d^* \in \{0, \dots, H - 1\}$ be the **smallest** depth with $a_{d^*} \not\equiv 2 \pmod 4$, if one exists.

- **Case 1 (Leaf column: $a_d \equiv 2 \pmod 4$ for all $d \in \{0, \dots, H - 1\}$).**
  For each $d \in \{0, \dots, H - 1\}$, let $j_d := \lfloor a_d / 4 \rfloor \bmod r$ (the $b$ bits immediately above the low 2 bits of $a_d$), and let $p := \sum_{d=0}^{H-1} j_d r^{H - 1 - d} \in [r^H]$ (formed directly by concatenating $j_0, \dots, j_{H-1}$).
  - If $t_{\mathrm{leaf}} = 0$ (**`LeafEntry`**; unconditional): map $\mathtt{IN}(H, \mathtt{L}, q) \mapsto \mathtt{IN\_CELL}(q)$ and $\mathtt{IN}(H, \mathtt{R}, q) \mapsto \mathtt{IN\_CELL}(q)$ for all $q \in [w]$; fix all other states.
  - If $1 \le t_{\mathrm{leaf}} \le w$ (**`LeafStep(p)`**):
    - If $1 \le p \le n$, column $t$ queries input bit $x_p$ (so $\sigma = x_p \in \{0, 1\}$); if $p = 0$, column $t$ is unconditional with $\sigma = \vdash$; if $p = n + 1$, unconditional with $\sigma = \dashv$; if $p > n + 1$, unconditional dummy cell mapping every $\mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$.
    - For $0 \le p \le n + 1$ and each $q \in [w]$, inspect $\delta(q, \sigma)$:
      - $\mathtt{ACC} \implies \mathtt{IN\_CELL}(q) \mapsto \mathtt{ACC}$;
      - $\mathtt{REJ} \implies \mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$;
      - $(q', 0) \implies \mathtt{IN\_CELL}(q) \mapsto \mathtt{IN\_CELL}(q')$;
      - $(q', -1) \implies \mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$ if $p = 0$, else $\mathtt{OUT}(H, \mathtt{L}, q')$;
      - $(q', +1) \implies \mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$ if $p = n + 1$, else $\mathtt{OUT}(H, \mathtt{R}, q')$.
    - Fix all states other than $\mathtt{IN\_CELL}(q)$.
  - If $t_{\mathrm{leaf}} = w + 1$ (**`LeafCleanup`**; unconditional): map $\mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$ for all $q \in [w]$; fix all other states.
  - If $w + 2 \le t_{\mathrm{leaf}} \le 2w - 1$: **`Identity`** (fix all states).

- **Case 2 (Internal boundary column: smallest $d^* \in \{0, \dots, H - 1\}$ with $a_{d^*} \not\equiv 2 \pmod 4$).**
  All columns in Case 2 are **unconditional** (query $x_1$ with $\delta_0 = \delta_1$). Let $\mathrm{low} \in [T_{H - 1 - d^*}]$ be the integer formed by all bits of $t$ strictly below block $a_{d^*}$, namely $(a_{d^*+1}, \dots, a_{H-1}, t_{\mathrm{leaf}})$.
  - If $a_{d^*} = 0$ and $\mathrm{low} = 0$ (**`Entry(d*)`**):
    $$\mathtt{IN}(d^*, \mathtt{L}, q) \mapsto \mathtt{PARKED}(d^*, 0, \mathtt{L}, q), \qquad \mathtt{IN}(d^*, \mathtt{R}, q) \mapsto \mathtt{PARKED}(d^*, r - 1, \mathtt{R}, q);$$
    fix all other states.
  - If $a_{d^*} \equiv 1 \pmod 4$ and $\mathrm{low} = 0$ (**`PreCall(d*, j)`**, where $j := \lfloor a_{d^*} / 4 \rfloor \bmod r$):
    $$\mathtt{PARKED}(d^*, j, \mathrm{side}, q) \mapsto \mathtt{IN}(d^* + 1, \mathrm{side}, q) \qquad (\mathrm{side} \in \{\mathtt{L}, \mathtt{R}\},\; q \in [w]);$$
    fix all other states.
  - If $a_{d^*} \equiv 3 \pmod 4$ and $\mathrm{low} = 0$ (**`PostCall(d*, j)`**, where $j := \lfloor a_{d^*} / 4 \rfloor \bmod r$):
    $$\mathtt{OUT}(d^* + 1, \mathtt{L}, q) \mapsto \begin{cases} \mathtt{OUT}(d^*, \mathtt{L}, q) & \text{if } j = 0, \\ \mathtt{PARKED}(d^*, j - 1, \mathtt{R}, q) & \text{if } j > 0, \end{cases}$$
    $$\mathtt{OUT}(d^* + 1, \mathtt{R}, q) \mapsto \begin{cases} \mathtt{OUT}(d^*, \mathtt{R}, q) & \text{if } j = r - 1, \\ \mathtt{PARKED}(d^*, j + 1, \mathtt{L}, q) & \text{if } j < r - 1; \end{cases}$$
    fix all other states.
  - If $a_{d^*} = 4M - 1$ and $\mathrm{low} = 1$ (**`Cleanup(d*)`**):
    $$\mathtt{PARKED}(d^*, j, \mathrm{side}, q) \mapsto \mathtt{REJ} \qquad (\text{for all } j \in [r],\; \mathrm{side} \in \{\mathtt{L}, \mathtt{R}\},\; q \in [w]);$$
    fix all other states. *(Note: $T_{H - 1 - d^*} \ge T_0 = 2w \ge 16 \ge 2$, so $\mathrm{low} = 0$ and $\mathrm{low} = 1$ are distinct consecutive columns inside the final sub-block $a_{d^*} = 4M - 1 = 4(M - 1) + 3$, executing `PostCall(d*, r - 1)` immediately followed by `Cleanup(d*)`.)*
  - In all other subcases of Case 2: **`Identity`** (fix all states).

Observe immediately that every column $t \in [T_H]$ queries at most one input bit $x_p$, and every vertex in column $t$ queries the same bit; hence $P_n$ is **layer-oblivious**.

### 2.3 Correctness and Parameter Bounds

For any depth $d \in \{0, \dots, H\}$ and prefix $\alpha = (j_0, \dots, j_{d-1}) \in [r]^d$, fix any outer block values $a_0, \dots, a_{d-1} \in [4M]$ with $a_u \equiv 2 \pmod 4$ and $\lfloor a_u / 4 \rfloor \equiv j_u \pmod r$ for all $u < d$. Let $P(d, \alpha)$ be the contiguous slice of $T_{H - d}$ columns having top $d$ blocks $(a_0, \dots, a_{d-1})$. By the column decoder above, the transition function of every column inside $P(d, \alpha)$ depends only on $(d, \alpha)$ and the bottom $B_{\mathrm{blk}}(H - d) + B_{\mathrm{leaf}}$ bits of $t$, not on the pass indices $\lfloor a_u / (4r) \rfloor$ for $u < d$. Let $F_{d, \alpha} : \mathcal{S} \to \mathcal{S}$ be the composition of all $T_{H - d}$ column transitions of $P(d, \alpha)$ on input $x \in \{0, 1\}^n$.

**Lemma 2.1 (Inductive Interval Contract).** *For every $d \in \{0, \dots, H\}$ and every $\alpha \in [r]^d$:*
1. *(Outer-state preservation)* *For every state $s \in \mathcal{S}$ that is $\mathtt{ACC}$, $\mathtt{REJ}$, or tagged with depth $d' < d$ (i.e., $\mathtt{IN}(d', \cdot, \cdot)$, $\mathtt{OUT}(d', \cdot, \cdot)$, or $\mathtt{PARKED}(d', \cdot, \cdot, \cdot)$ with $d' < d$), every individual column of $P(d, \alpha)$ fixes $s$; in particular $F_{d, \alpha}(s) = s$.*
2. *(Exact interval simulation)* *For every $q \in [w]$:*
   $$F_{d, \alpha}\big(\mathtt{IN}(d, \mathtt{L}, q)\big) = \mathrm{embed}_d\!\left(\mathrm{Exit}_{I(d, \alpha)}\big(p_L(d, \alpha), q\big)\right), \qquad F_{d, \alpha}\big(\mathtt{IN}(d, \mathtt{R}, q)\big) = \mathrm{embed}_d\!\left(\mathrm{Exit}_{I(d, \alpha)}\big(p_R(d, \alpha), q\big)\right).$$

*Proof.* Part (1) is immediate from the column decoder: every column inside $P(d, \alpha)$ has $a_u \equiv 2 \pmod 4$ for all $u < d$, so it is either a leaf column (which modifies only $\mathtt{IN}(H, \cdot, \cdot)$ and $\mathtt{IN\_CELL}(\cdot)$) or an internal boundary column at some depth $d^* \ge d$ (which modifies only $\mathtt{IN}(d^*, \cdot, \cdot)$, $\mathtt{PARKED}(d^*, \cdot, \cdot, \cdot)$, and $\mathtt{OUT}(d^* + 1, \cdot, \cdot)$). Since $H \ge d$ and $d^* + 1 > d^* \ge d$, no column inside $P(d, \alpha)$ alters $\mathtt{ACC}$, $\mathtt{REJ}$, or any state tagged with depth $d' < d$.

We prove Part (2) by downward induction on $d = H, H - 1, \dots, 0$.

**Base case ($d = H$).** Here $I(H, \alpha) = \{p\}$ with $p = p(\alpha) = p_L = p_R$, and $P(H, \alpha)$ consists of $T_0 = 2w$ leaf columns indexed by $t_{\mathrm{leaf}} \in [2w]$. Column $t_{\mathrm{leaf}} = 0$ (`LeafEntry`) maps both $\mathtt{IN}(H, \mathtt{L}, q)$ and $\mathtt{IN}(H, \mathtt{R}, q)$ to $\mathtt{IN\_CELL}(q)$.
- If $p > n + 1$, column $t_{\mathrm{leaf}} = 1$ maps $\mathtt{IN\_CELL}(q) \mapsto \mathtt{REJ}$, which is preserved through $t_{\mathrm{leaf}} = 2w - 1$, matching $\mathrm{Exit}_{\{p\}}(p, q) = \mathtt{REJ}$.
- If $0 \le p \le n + 1$, let $q^{(0)} := q$ and trace $A$ on cell $p$ scanning $\sigma = \tau(x)_p$.
  - *Subcase (a):* $A$ leaves cell $p$, halts, or steps off the tape at some first step $k \ge 1$, following stationary moves $q^{(0)} \to q^{(1)} \to \dots \to q^{(k-1)}$ and then taking a non-stationary / halting action at step $k$. The states $q^{(0)}, \dots, q^{(k-1)} \in [w]$ must be pairwise distinct (otherwise $A$ would repeat a state on cell $p$ and loop forever without reaching step $k$), so $k \le w$. Inductively, after $t_{\mathrm{leaf}} = i < k$ the BP state is $\mathtt{IN\_CELL}(q^{(i)})$; at $t_{\mathrm{leaf}} = k \le w$, `LeafStep(p)` maps $\mathtt{IN\_CELL}(q^{(k-1)})$ to $\mathrm{embed}_H(\mathrm{Exit}_{\{p\}}(p, q))$, which lies in $\{\mathtt{ACC}, \mathtt{REJ}, \mathtt{OUT}(H, \mathtt{L}, \cdot), \mathtt{OUT}(H, \mathtt{R}, \cdot)\}$ and is therefore fixed by all remaining columns $t_{\mathrm{leaf}} = k + 1, \dots, 2w - 1$.
  - *Subcase (b):* $A$ takes $w$ consecutive stationary moves on cell $p$, visiting $w + 1$ states $q^{(0)}, \dots, q^{(w)} \in [w]$. By the Pigeonhole Principle, $q^{(i)} = q^{(j)}$ for some $0 \le i < j \le w$, so $A$ is in an infinite stationary loop on cell $p$ and $\mathrm{Exit}_{\{p\}}(p, q) = \mathtt{REJ}$. After $t_{\mathrm{leaf}} = w$, the BP state is $\mathtt{IN\_CELL}(q^{(w)})$; column $t_{\mathrm{leaf}} = w + 1$ (`LeafCleanup`) maps it to $\mathtt{REJ}$, which is fixed through $t_{\mathrm{leaf}} = 2w - 1$.

**Inductive step ($d < H$).** Assume Lemma 2.1 holds for $d + 1$. Let $\alpha_j := \alpha \cdot j$ ($j \in [r]$) denote the $r$ children of $(d, \alpha)$, partitioning $I(d, \alpha)$ into consecutive subintervals $I_0, I_1, \dots, I_{r-1}$ where $p_L(d, \alpha) = p_L(d + 1, \alpha_0)$, $p_R(d, \alpha) = p_R(d + 1, \alpha_{r-1})$, and $p_R(d + 1, \alpha_j) + 1 = p_L(d + 1, \alpha_{j+1})$ for $0 \le j \le r - 2$.

Fix an entry $(\mathrm{side}_0, q_0) \in \{\mathtt{L}, \mathtt{R}\} \times [w]$ into $I(d, \alpha)$. Define the **macro-trajectory** starting from macro-state $c_0 \in [r] \times \{\mathtt{L}, \mathtt{R}\} \times [w]$, where $c_0 := (0, \mathtt{L}, q_0)$ if $\mathrm{side}_0 = \mathtt{L}$ and $c_0 := (r - 1, \mathtt{R}, q_0)$ if $\mathrm{side}_0 = \mathtt{R}$. Inductively, given $c_i = (j_i, \mathrm{side}_i, q_i)$, let $e_i := \mathrm{Exit}_{I_{j_i}}(p_{\mathrm{side}_i}(d + 1, \alpha_{j_i}), q_i)$:
- If $e_i \in \{\mathtt{ACC}, \mathtt{REJ}\}$, or $e_i = (\mathtt{L\_OUT}, q')$ with $j_i = 0$, or $e_i = (\mathtt{R\_OUT}, q')$ with $j_i = r - 1$, the macro-trajectory **terminates** at step $m := i + 1$ with outcome $e^* := e_i$.
- Otherwise, either $e_i = (\mathtt{L\_OUT}, q')$ with $j_i > 0$—meaning $A$ crosses from $p_L(d + 1, \alpha_{j_i})$ to $p_R(d + 1, \alpha_{j_i - 1})$ in state $q'$—so we set $c_{i+1} := (j_i - 1, \mathtt{R}, q')$; or $e_i = (\mathtt{R\_OUT}, q')$ with $j_i < r - 1$—meaning $A$ crosses from $p_R(d + 1, \alpha_{j_i})$ to $p_L(d + 1, \alpha_{j_i + 1})$ in state $q'$—so we set $c_{i+1} := (j_i + 1, \mathtt{L}, q')$.

*Claim (Macro-Pigeonhole):* If the macro-trajectory terminates at step $m$, then $m \le 2 r w$ and $\mathrm{Exit}_{I(d, \alpha)}(p_{\mathrm{side}_0}(d, \alpha), q_0) = e^*$. If it does not terminate within $2 r w$ steps (so $c_0, \dots, c_{2rw}$ are all defined), then $A$ loops forever inside $I(d, \alpha)$ and $\mathrm{Exit}_{I(d, \alpha)}(p_{\mathrm{side}_0}(d, \alpha), q_0) = \mathtt{REJ}$.

*Proof of Claim.* Because $|[r] \times \{\mathtt{L}, \mathtt{R}\} \times [w]| = 2 r w$, any sequence of $2 r w + 1$ macro-states $c_0, \dots, c_{2rw}$ must contain a repetition $c_a = c_b$ with $0 \le a < b \le 2 r w$. Each macro-step corresponds to at least one actual step of $A$ (moving across at least one child boundary), so $A$ revisits the identical full configuration $(p_{\mathrm{side}_a}(d+1, \alpha_{j_a}), q_a)$ after a positive number of steps while staying inside $I(d, \alpha)$; by determinism, $A$ loops forever inside $I(d, \alpha)$ and never terminates. Conversely, if the macro-trajectory terminates at $m \le 2 r w$ with $e^*$, concatenating the $m$ segments yields the exact run of $A$ inside $I(d, \alpha)$ up to its first exit or halt, giving $\mathrm{Exit}_{I(d, \alpha)}(p_{\mathrm{side}_0}(d, \alpha), q_0) = e^*$. $\blacksquare$

Now trace $P(d, \alpha)$ starting from $\mathtt{IN}(d, \mathrm{side}_0, q_0)$:
1. **Block $a_d = 0$:** Column $\mathrm{low} = 0$ (`Entry(d)`) maps $\mathtt{IN}(d, \mathrm{side}_0, q_0) \mapsto \mathtt{PARKED}(d, c_0)$; all columns with $\mathrm{low} > 0$ are identity.
2. **Slots $s = 0, 1, \dots, M - 1$:** Write $s = u r + j$ with pass $u \in [K]$ ($K = 2 r w$) and child $j \in [r]$. Slot $s$ spans sub-blocks $a_d \in \{4s + 1, 4s + 2, 4s + 3\}$ (up to $\mathrm{low} = 0$ of $a_d = 4s + 3$):
   - If the state entering slot $s$ is already terminal ($\mathtt{ACC}$, $\mathtt{REJ}$, or $\mathtt{OUT}(d, \cdot, \cdot)$), or is $\mathtt{PARKED}(d, j', \cdot, \cdot)$ with $j' \neq j$, then `PreCall(d, j)` fixes it, $P(d + 1, \alpha_j)$ fixes it (by Part (1) for depth $d + 1$, since depth $d < d + 1$), and `PostCall(d, j)` fixes it.
   - If the state entering slot $s$ is $\mathtt{PARKED}(d, j, \mathrm{side}, q) = \mathtt{PARKED}(d, c_i)$ (matching $j$), then:
     - `PreCall(d, j)` maps it to $\mathtt{IN}(d + 1, \mathrm{side}, q)$;
     - by the induction hypothesis (Part (2) at depth $d + 1$), $P(d + 1, \alpha_j)$ maps $\mathtt{IN}(d + 1, \mathrm{side}, q)$ to $\mathrm{embed}_{d+1}(e_i)$;
     - `PostCall(d, j)` maps $\mathrm{embed}_{d+1}(e_i)$ to $\mathrm{embed}_d(e^*)$ if the macro-trajectory terminates at step $i + 1$, or to $\mathtt{PARKED}(d, c_{i+1})$ otherwise.
3. **One-pass progress:** During any pass $u \in [K]$ (slots $j = 0, 1, \dots, r - 1$), if the state entering pass $u$ is $\mathtt{PARKED}(d, c_i)$ with $c_i = (j^*, \mathrm{side}^*, q^*)$, then slots $j < j^*$ leave it unchanged, slot $j = j^*$ advances it to either $\mathrm{embed}_d(e^*)$ or $\mathtt{PARKED}(d, c_{i+1})$, and slots $j > j^*$ can only advance it further along the macro-trajectory. By induction on $u = 0, 1, \dots, K$, after $u$ passes the BP state is either $\mathrm{embed}_d(e^*)$ (if the macro-trajectory terminated in $m$ steps) or $\mathtt{PARKED}(d, c_{i_u})$ for some $i_u \ge u$.
4. **Termination and `Cleanup(d)`:** After all $K = 2 r w$ passes (i.e., right after $\mathrm{low} = 0$ of $a_d = 4M - 1$, which executes `PostCall(d, r - 1)`):
   - If the macro-trajectory terminated at step $m \le 2 r w$, then the state cannot be $\mathtt{PARKED}(d, c_{i_K})$ with $i_K \ge 2 r w \ge m$ (as $c_m$ does not exist); hence the state is already $\mathrm{embed}_d(e^*) = \mathrm{embed}_d(\mathrm{Exit}_{I(d, \alpha)}(p_{\mathrm{side}_0}(d, \alpha), q_0))$. Column $\mathrm{low} = 1$ (`Cleanup(d)`) and all $\mathrm{low} \ge 2$ fix $\mathrm{embed}_d(e^*)$.
   - If the macro-trajectory did not terminate within $2 r w$ steps, the state right before `Cleanup(d)` is $\mathtt{PARKED}(d, c_{i_K})$. Column $\mathrm{low} = 1$ (`Cleanup(d)`) maps $\mathtt{PARKED}(d, c_{i_K}) \mapsto \mathtt{REJ} = \mathrm{embed}_d(\mathrm{Exit}_{I(d, \alpha)}(p_{\mathrm{side}_0}(d, \alpha), q_0))$, and all columns $\mathrm{low} \ge 2$ fix $\mathtt{REJ}$.

This completes the induction. $\square$

**Theorem 2.2 (Quantitative 2DFA-to-Leveled-BP Simulation).** *For every input length $n \ge 1$, every integer $b \ge 3$, and every $w$-state deterministic 2DFA $A$ with $w = 2^b$, the layer-oblivious leveled Boolean branching program $P_n$ constructed in §2.2 accepts the exact same subset of $\{0, 1\}^n$ as $A$, and satisfies:*
$$\mathrm{width}(P_n) = W_{\mathrm{bf}} \le 32 (H + 1) w^2, \qquad \mathrm{length}(P_n) = T_H < 2 w^5 (n + 2)^4,$$
*where $H = \lceil \lceil \log_2(n + 2) \rceil / b \rceil$. More sharply, $T_H < 2 w^{4 + 3/b} (n + 2)^{3 + 3/b}$.*

*Proof.* Applying Lemma 2.1 at the root $(d = 0, \alpha = \varepsilon)$ to the start state $\mathtt{IN}(0, \mathtt{L}, q_0)$ gives final state $\mathrm{embed}_0(\mathrm{Exit}_{I(0, \varepsilon)}(0, q_0))$. Since $p_L(0, \varepsilon) = 0$ and $p_R(0, \varepsilon) \ge n + 1$, the exit outcome is $\mathtt{ACC}$ iff $A$ accepts $x$ and $\mathtt{REJ}$ otherwise; thus $P_n$ accepts $x$ iff $A$ accepts $x$.

For the length bound, recall $m = \lceil \log_2(n + 2) \rceil$ satisfies $2^{m - 1} < n + 2$, and $H = \lceil m / b \rceil$ satisfies $b(H - 1) \le m - 1$, hence $b H \le m - 1 + b$ and
$$w^H = 2^{b H} \le 2^{m - 1 + b} < w (n + 2).$$
Therefore, since $2^{3H} = (2^{bH})^{3/b} = (w^H)^{3/b}$,
$$T_H = 2^{b + 1} \cdot 2^{3b H} \cdot 2^{3H} = 2 w \cdot (w^H)^{3 + 3/b} < 2 w \cdot \big(w(n + 2)\big)^{3 + 3/b} = 2 w^{4 + 3/b} (n + 2)^{3 + 3/b}.$$
For $b \ge 3$, we have $3/b \le 1$, giving $T_H < 2 w^5 (n + 2)^4$. The width bound $W_{\mathrm{bf}} = 16 \cdot 2^{\lceil \log_2(H + 1) \rceil} w^2 \le 32(H + 1)w^2$ is immediate. $\square$

*Remark 2.3 (Length–width trade-off).* Setting branching factor $r = w^c = 2^{cb}$ for any fixed integer $c \ge 1$ (keeping $K = 2rw$, $M = Kr = 2r^2 w = 2^{(2c+1)b + 1}$, and $H = \lceil m/(cb) \rceil$) yields width $O(H r w) = O(\frac{\log n}{c \log w} w^{c+1})$ and length $2w \cdot (4M)^H = O(w^{O(c)} n^{2 + 1/c + 3/(cb)})$, bringing the exponent arbitrarily close to $2$ when $w = \omega(1)$.

---

## 3. `DLOGTIME`-Uniform Simulation of Non-Oblivious $\mathrm{DSPACE}(s(n))$

**Theorem 3.1 (General `DLOGTIME`-Uniform Space-to-BP Simulation).** *Let $s : \mathbb{N} \to \mathbb{N}_{\ge 1}$ be any `DLOGTIME`-computable space bound with $s(n) = O(\log n)$. Every language $B \in \mathrm{DSPACE}(s(n))$ (accepted by an arbitrary, possibly non-oblivious and possibly non-halting deterministic TM with $s(n)$ endmarker-delimited worktape cells) is accepted by a `DLOGTIME`-uniform family $\{P_n\}$ of layer-oblivious leveled Boolean branching programs of:*
$$\mathrm{width}(P_n) = O\!\left(\frac{\log n}{s(n)} \cdot 2^{O(s(n))}\right), \qquad \mathrm{length}(P_n) = O\!\left(n^4 \cdot 2^{O(s(n))}\right).$$

*Proof.* Let $M$ be a deterministic offline TM with finite control $Q$ ($|Q| \ge 2$), $k_{\mathrm{tapes}} \ge 1$ worktapes over alphabet $\Gamma$ ($|\Gamma| \ge 2$), and $s(n)$ endmarker-delimited cells on each worktape. For each fixed $n \ge 16$, encode an internal configuration of $M$ as a fixed-width binary string $q$ storing the control state in $Q$ together with, for each of the $k_{\mathrm{tapes}}$ worktapes, the $s(n)$ symbols in $\Gamma$ and a 1-bit `head_mark` flag at each of the $s(n) + 2$ tape positions $\{0, 1, \dots, s(n) + 1\}$ (marking the unique cell or endmarker $\vdash_w, \dashv_w$ currently scanned by that worktape head). This takes
$$b(n) := \max\Big(3,\; \lceil \log_2 |Q| \rceil + k_{\mathrm{tapes}} \big(s(n) + 2 + s(n) \lceil \log_2 |\Gamma| \rceil\big)\Big)$$
bits. Set $w = r := 2^{b(n)}$. Then $M$ on inputs of length $n$ is identically a $w$-state 2DFA $A_n$ (invalid codes—e.g., out-of-range control/symbol codes or any worktape without a unique `head_mark = 1`—map immediately to $\mathtt{REJ}$). Note that $b(n) = \Theta(s(n))$ and $w = 2^{b(n)} = 2^{O(s(n))}$.

By Theorem 2.2, the layer-oblivious leveled BP $P_n$ accepts $B \cap \{0, 1\}^n$ with width $W_{\mathrm{bf}} \le 32(H + 1) w^2 = O\!\left(\frac{\log n}{s(n)} \cdot 2^{O(s(n))}\right)$ and length $T_H < 2 w^5 (n + 2)^4 = O(n^4 \cdot 2^{O(s(n))})$. (For $n < 16$, use a fixed finite lookup table.)

**Verification of `DLOGTIME`-Uniformity.** We verify that a deterministic random-access multi-tape TM computes $L(n) = T_H$, $W(n) = W_{\mathrm{bf}}$, the queried input bit $p(t)$, and the transition $\delta_b(t, v)$ in deterministic time $O(\log n)$:

1. *Parameters ($O(\log n)$ time):* Given $n$ in binary (bit-length $\ell = \lfloor \log_2 n \rfloor + 1 = O(\log n)$), compute $m = \lceil \log_2(n + 2) \rceil$ in $O(\log n)$ time (by adding $2$ to $n$ and counting its bits) and $s(n)$ in $O(\log n)$ time (by hypothesis). Computing $b = b(n) = O(\log n)$ (which has $O(\log\log n)$ bits) takes $O((\log\log n)^2) = o(\log n)$ time, as does dividing $m$ by $b$ to obtain $H = \lceil m / b \rceil$, $h_{\mathrm{bits}} = \lceil \log_2(H + 1) \rceil$, $B_{\mathrm{blk}} = 3b + 3$, $B_{\mathrm{leaf}} = b + 1$, and $B_{\mathrm{tot}} = B_{\mathrm{blk}} H + B_{\mathrm{leaf}} = O(\log n)$.
2. *Single-pass block decoding of $t$ ($O(\log n)$ time):* Mark a ruler of $B_{\mathrm{blk}} = 3b + 3$ cells on a scratch tape (time $O(b) \le O(\log n)$). Scan the $B_{\mathrm{tot}}$-bit binary string $t$ once from MSB to LSB, using the ruler to delimit consecutive blocks $a_0, a_1, \dots, a_{H-1}$ in $O(1)$ time per bit of $t$ (moving the ruler head in lockstep with the scan head):
   - While reading block $a_d$, copy bits $2, \dots, b + 1$ (from the LSB of $a_d$, i.e., $j_d = \lfloor a_d / 4 \rfloor \bmod r$) onto a leaf-index tape, and check its bottom two bits (`a_d & 3`).
   - If `a_d & 3 == 2`, increment a depth counter $d$ (amortized $O(1)$ per block) and continue to block $d + 1$.
   - At the first block $d^*$ with `a_{d*} & 3 != 2`, record $d^*$ and $a_{d^*}$ (stored in $O(b)$ space), then scan the remaining bits of $t$ in a single linear pass ($O(\log n)$ time) to decide whether $\mathrm{low} = 0$, $\mathrm{low} = 1$, or $\mathrm{low} \ge 2$, and whether $a_{d^*} = 4M - 1$ (all $3b + 3$ bits equal $1$).
   - Total scanning time: $O(B_{\mathrm{tot}}) = O(\log n)$.
3. *Evaluating the column transition ($O(\log n)$ time):*
   - In Case 2 (internal boundary), `Entry(d*)`, `PreCall(d*, j)`, `PostCall(d*, j)`, `Cleanup(d*)`, and `Identity` only inspect and modify the fixed bit-fields `(kind, d, slot, side, q)` of $v$ (bit-length $2b + h_{\mathrm{bits}} + 4 = O(\log n)$), testing equality with $d^*, d^* + 1, j, 0, r - 1$ and incrementing/decrementing `slot` by $1$. Each takes $O(b + h_{\mathrm{bits}}) = O(\log n)$ time.
   - In Case 1 (leaf column), the leaf-index tape already holds the binary representation of $p \in [r^H]$ (length $b H = O(\log n)$ bits). Comparing $p$ with $0$ and $n + 1$ takes $O(\log n)$ time. For `LeafStep(p)` with $0 \le p \le n + 1$, simulating one transition step $\delta(q, \sigma)$ of $M$ scans the $b$-bit string $q$ once to validate uniqueness of each `head_mark = 1` and read the control state and $k_{\mathrm{tapes}}$ scanned worktape symbols, looks up $M$'s constant-size transition table, and updates the control state, written symbols, and adjacent $\{-1, 0, +1\}$ shifts of each `head_mark` in a second linear pass over $q$. Storing the 1-bit `head_mark` per worktape cell inside $q$ (still $O(s(n))$ bits) keeps head lookup and update strictly $O(b) = O(s(n)) \le O(\log n)$ even when $s(n) = \Theta(\log n)$, avoiding the $O(s(n)\log s(n))$ overhead of indexing by a binary head counter.

Hence every uniformity query runs in deterministic time $O(\log n)$. $\square$

**Corollary 3.2.** *$\mathrm{DSPACE}(\log\log n) \subseteq \mathsf{PLWBP}_{\mathrm{obliv}}$. More precisely, every $B \in \mathrm{DSPACE}(\log\log n)$ is accepted by a `DLOGTIME`-uniform family of layer-oblivious leveled Boolean branching programs of length $n^{3 + o(1)} < O(n^4 \log^{O(1)} n)$ and width $O(\log^{O(1)} n)$.*

*Proof.* Apply Theorem 3.1 with $s(n) = O(\log\log n)$, padding $b(n)$ up to $\max(b(n), \lceil \log_2 \log_2 n \rceil)$ (which remains $O(\log\log n)$ and `DLOGTIME`-computable). Then $w = 2^{b(n)} = \log^{O(1)} n$, $b(n) \ge \log_2 \log_2 n \to \infty$, $H = O(\log n / \log\log n)$, width is $W_{\mathrm{bf}} \le 32(H + 1) w^2 = O(\log^{O(1)} n)$, and length is $T_H < 2 w^{4 + 3/b(n)} (n + 2)^{3 + 3/b(n)} = n^{3 + o(1)} < 2 w^5 (n + 2)^4$. $\square$

---

## 4. $\mathrm{FO}$-Closure and Proof of the Main Theorem

To establish all five equalities of Theorem 1.1 in a completely self-contained manner, we prove two complementary theorems: (i) $\mathsf{PLWBP}_{\mathrm{obliv}}$ is closed under $\mathrm{FO}$-Turing reductions (Theorem 4.2), and (ii) every language in $\mathsf{PLWBP}_{\mathrm{unif}}$ is $\mathrm{FO}$-many-one reducible to a strictly one-way oblivious $\mathrm{DSPACE}(\log\log n)$ language (Theorem 4.3).

### 4.1 `DLOGTIME`-Uniform Schoolbook Multiplication-Accumulation BP

To avoid invoking $O(\log^2 n)$-time multiplication inside a `DLOGTIME` machine (or citing external `FO` arithmetic characterizations), we construct a direct `DLOGTIME`-uniform polylog-width BP verifying $A \cdot B + C = D$ on $O(\log n)$-bit integers.

**Lemma 4.1 (Schoolbook Multiply-Add Verification BP).** *Fix a constant integer $k \ge 1$. Given $\ell = \lfloor \log_2 n \rfloor + 1 = \lceil \log_2(n + 1) \rceil$ (so $n < 2^\ell$ strictly) and integers $A, D \in [2^{k\ell}]$ and $B, C \in [2^\ell]$ in binary, there is a `DLOGTIME`-uniform unconditional leveled branching program $P_{\mathrm{mac}}(A, B, C, D)$ of exact power-of-2 length $2^{2\ell_1} = O(\log^2 n)$ and exact power-of-2 width $2^{\ell_1 + 2} = O(\log n)$ (where $\ell_1 := \lceil \log_2((k + 1)\ell + 1) \rceil$) that starts at vertex $0$ and ends at vertex $1$ iff $A \cdot B + C = D$, and at vertex $0$ otherwise.*

*Proof.* Set $L_{\mathrm{bit}} := (k + 1)\ell$ and $M_1 := 2^{\ell_1} \ge L_{\mathrm{bit}} + 1$. Since $A \le 2^{k\ell} - 1$ and $B, C \le 2^\ell - 1$,
$$A \cdot B + C \;\le\; (2^{k\ell} - 1)(2^\ell - 1) + (2^\ell - 1) \;=\; 2^{(k+1)\ell} - 2^{k\ell} \;<\; 2^{L_{\mathrm{bit}}}.$$
Hence $A \cdot B + C = D$ holds iff the binary expansions of $A \cdot B + C$ and $D$ agree at every bit position $u \in \{0, 1, \dots, L_{\mathrm{bit}} - 1\}$ (with $D_u := 0$ for $u \ge k\ell$).

Index the $M_1^2 = 2^{2\ell_1}$ columns by pairs $(u, r) \in [M_1] \times [M_1]$ in lexicographic order. Encode states $(\mathrm{bad}, \mathrm{acc}) \in \{0, 1\} \times [2 M_1]$ as integers $\mathrm{bad} \cdot 2 M_1 + \mathrm{acc} \in [4 M_1]$ (width $4 M_1 = 2^{\ell_1 + 2}$), so $(0, 0)$ is vertex $0$ (start and rejecting sink) and $(0, 1)$ is vertex $1$ (accepting sink). For each bit column $u \in [L_{\mathrm{bit}}]$:
- At $r = 0$: add $C_u$ (where $C_u := 0$ for $u \ge \ell$) to $\mathrm{acc}$; if $0 \le u < k\ell$, also add $A_u \cdot B_0$ to $\mathrm{acc}$.
- At $1 \le r \le \ell - 1$: if $0 \le u - r < k\ell$, add $A_{u - r} \cdot B_r \in \{0, 1\}$ to $\mathrm{acc}$.
- At $r = \ell$: if $(\mathrm{acc} \bmod 2) \neq D_u$, set $\mathrm{bad} \leftarrow 1$; then set $\mathrm{acc} \leftarrow \lfloor \mathrm{acc} / 2 \rfloor$.
- At $\ell < r < M_1$: identity.

For $u \ge L_{\mathrm{bit}}$ (note $L_{\mathrm{bit}} \le M_1 - 1$), all columns are identity except the final column $(M_1 - 1, M_1 - 1)$, which maps $(0, 0) \mapsto (0, 1)$ (vertex $1$) and all other states to $(0, 0)$ (vertex $0$).

*No-overflow invariant:* By induction on $u \in [L_{\mathrm{bit}}]$, at the start of column $u$ the carry $\mathrm{acc}$ satisfies $\mathrm{acc} \le \ell$: clearly $0 \le \ell$ at $u = 0$, and during column $u$ we add at most $1 + \ell$ bits, so $\mathrm{acc} \le 2\ell + 1 \le M_1 < 2 M_1$ throughout column $u$, and after shifting right at $r = \ell$ the carry into column $u + 1$ is $\lfloor \mathrm{acc} / 2 \rfloor \le \lfloor (2\ell + 1)/2 \rfloor = \ell$. Moreover, since $A \cdot B + C < 2^{L_{\mathrm{bit}}}$, the carry exiting column $L_{\mathrm{bit}} - 1$ is $0$. Thus the final state at $(M_1 - 1, M_1 - 1)$ is vertex $1$ iff $A \cdot B + C = D$.

*`DLOGTIME`-uniformity:* Given $(u, r)$ (bit-length $2\ell_1 = O(\log\log n)$) and binary $A, B, C, D$ (total bit-length $O(k \log n) = O(\log n)$), reading single bits $A_{u-r}, B_r, C_u, D_u$ and updating $(\mathrm{bad}, \mathrm{acc})$ takes $O(\log n)$ time. $\square$

### 4.2 Closure of $\mathsf{PLWBP}_{\mathrm{obliv}}$ under $\mathrm{FO}$-Turing Reductions

**Theorem 4.2 ($\mathrm{FO}$-Turing Closure).** *If $B \in \mathsf{PLWBP}_{\mathrm{obliv}}$, then $\mathrm{FO}_T(B) \subseteq \mathsf{PLWBP}_{\mathrm{obliv}}$.*

*Proof.* Let $B \in \mathsf{PLWBP}_{\mathrm{obliv}}$ be accepted by a `DLOGTIME`-uniform family $\{P_{B, m}\}_{m \ge 1}$ of layer-oblivious leveled Boolean branching programs, and let $c_\varepsilon \in \{0, 1\}$ denote whether the empty string $\varepsilon \in B$. Since $P_{B, m}$ has polynomial length and polylogarithmic width, there exist integer constants $C_B, c_B, k_B \ge 2$ such that for **all** $m \ge 1$,
$$L_B(m) \le C_B \cdot m^{c_B}, \qquad W_B(m) \le C_B \cdot \big(\lceil \log_2(m + 2) \rceil\big)^{k_B}.$$
Without loss of generality (adding one final collapse column mapping $F_m \to 1$ and $[W_B(m)] \setminus F_m \to 0$, and renumbering start vertex to $0$), $P_{B, m}$ starts at vertex $0$ and ends at vertex $1$ iff $u \in B$ and at vertex $0$ iff $u \notin B$.

Let $\varphi$ be an $\mathrm{FO}[<, +, \times, \mathrm{BIT}](B)$ sentence. We prove by structural induction on every subformula $\psi(\vec{x})$ of $\varphi$ (with $r$ free variables $\vec{x} = (x_1, \dots, x_r) \in [n]^r$) that there exists a `DLOGTIME`-uniform family $\{P_{\psi, n, \vec{x}}\}$ of layer-oblivious leveled Boolean branching programs (the uniformity machine receiving $(n, \vec{x}, t, v, b)$ in binary) such that:
- $P_{\psi, n, \vec{x}}$ has exact power-of-2 length $L_\psi(n) = 2^{\Lambda_\psi(n)} = n^{O(1)}$ and exact power-of-2 width $W_\psi(n) = 2^{\beta_\psi(n)} = \log^{O(1)} n$, both independent of $\vec{x}$ and with $\Lambda_\psi(n), \beta_\psi(n)$ computable in `DLOGTIME` from $n$;
- on every input $X \in \{0, 1\}^n$, starting at vertex $0$ in column $0$, $P_{\psi, n, \vec{x}}$ ends at vertex $1$ in column $L_\psi(n)$ if $X \models \psi(\vec{x})$ and at vertex $0$ otherwise.

Set $\ell := \lfloor \log_2 n \rfloor + 1 = \lceil \log_2(n + 1) \rceil$ and $n' := 2^\ell$ (so $n < n' \le 2n$; in particular $n \in [2^\ell]$ strictly even when $n$ is a power of $2$).

1. **Atomic formulas:**
   - $\psi \equiv X(x_i)$: length $1$, width $2$; column $0$ queries input bit $x_i + 1$ (if $x_i < n$, else unconditional $0$), mapping $(0, b) \mapsto b$.
   - $\psi \equiv (x_i = x_j)$, $(x_i < x_j)$, $\mathrm{BIT}(x_i, x_j)$, or $(x_i + x_j = x_k)$: length $1$, width $2$; unconditional column mapping $0 \mapsto 1$ if the numeric relation holds (checked in $O(\log n)$ time from $\vec{x}$) and $0 \mapsto 0$ otherwise.
   - $\psi \equiv (x_i \cdot x_j = x_k)$: apply Lemma 4.1 with $k = 1$, $A = x_i$, $B = x_j$, $C = 0$, $D = x_k$ (length $O(\log^2 n)$, width $O(\log n)$).

2. **Negation $\psi \equiv \neg \psi_1$:** Same length $L_{\psi_1}$ and width $W_{\psi_1}$; identical to $P_{\psi_1, n, \vec{x}}$ on columns $t < L_{\psi_1} - 1$, and at the final column $t = L_{\psi_1} - 1$ swap target vertices $0 \leftrightarrow 1$.

3. **Disjunction $\psi \equiv \psi_1 \vee \psi_2$** (and $\psi_1 \wedge \psi_2 \equiv \neg(\neg\psi_1 \vee \neg\psi_2)$): Pad both $P_{\psi_1}, P_{\psi_2}$ with trailing identity columns and unused states to common power-of-2 length $L := \max(L_{\psi_1}, L_{\psi_2})$ and width $W := \max(W_{\psi_1}, W_{\psi_2})$. Take length $2L$ and width $2W$, encoding state $(\mathrm{done}, v) \in \{0, 1\} \times [W]$ as $\mathrm{done} \cdot W + v$ (so $(0, 0) = 0$ and $(0, 1) = 1$):
   - Columns $t \in \{0, \dots, L - 2\}$ run $P_{\psi_1}$ on $(0, v)$.
   - Column $t = L - 1$ queries $P_{\psi_1}$'s final-column bit: on bit $b$, let $r_b := \delta_{P_{\psi_1}}(L - 1, v, b) \in \{0, 1\}$ and map $(0, v) \xrightarrow{b} (r_b, 0)$.
   - Columns $t \in \{L, \dots, 2L - 2\}$ fix $(1, 0)$ (bypass wire) while running $P_{\psi_2}$ at column $t - L$ on $(0, v)$.
   - Final column $t = 2L - 1$ queries $P_{\psi_2}$'s final-column bit: map $(1, 0) \xrightarrow{b} (0, 1)$ (vertex $1$) and $(0, v) \xrightarrow{b} (0, \delta_{P_{\psi_2}}(L - 1, v, b))$. (Works for all $L \ge 1$.)

4. **Existential quantifier $\psi(\vec{x}) \equiv (\exists y)\, \psi_1(\vec{x}, y)$** (and $\forall y \equiv \neg\exists y\,\neg$): More generally, for any bound $N_{\mathrm{rng}} \le N_{\mathrm{pow}}$ where $N_{\mathrm{pow}}$ is a power of $2$, to quantify $(\exists y \in [N_{\mathrm{rng}}])\,\psi_1(\vec{x}, y)$ (with $N_{\mathrm{rng}} = n$, $N_{\mathrm{pow}} = n'$ for first-order variables), take exact power-of-2 length $N_{\mathrm{pow}} \cdot L_{\psi_1}$ indexed by $(y, \tau) \in [N_{\mathrm{pow}}] \times [L_{\psi_1}]$ and width $2 W_{\psi_1}$, encoding state $(\mathrm{found}, v) \in \{0, 1\} \times [W_{\psi_1}]$ as $\mathrm{found} \cdot W_{\psi_1} + v$ (start $(0, 0) = 0$):
   - For $y < N_{\mathrm{rng}}$:
     - For $\tau < L_{\psi_1} - 1$: fix $(1, 0)$ and run $P_{\psi_1, n, (\vec{x}, y)}$ on $(0, v)$.
     - At $\tau = L_{\psi_1} - 1$: on bit $b$, let $r_b := \delta_{P_{\psi_1, n, (\vec{x}, y)}}(L_{\psi_1} - 1, v, b) \in \{0, 1\}$. If $y < N_{\mathrm{pow}} - 1$, map $(1, 0) \xrightarrow{b} (1, 0)$ and $(0, v) \xrightarrow{b} (r_b, 0)$; if $y = N_{\mathrm{pow}} - 1$ (when $N_{\mathrm{rng}} = N_{\mathrm{pow}}$), map $(1, 0) \xrightarrow{b} (0, 1)$ and $(0, v) \xrightarrow{b} (0, r_b)$.
   - For $y \ge N_{\mathrm{rng}}$: identity for all $(y, \tau)$ except at the final column $(N_{\mathrm{pow}} - 1, L_{\psi_1} - 1)$, where $(1, 0) \mapsto (0, 1)$ and $(0, \cdot) \mapsto (0, 0)$.

5. **Horner Base-$n$ Conversion Predicate $\mathrm{EQ\_IDX}_k(n, \vec{y}, q)$:** For any fixed $k \ge 1$, given $\vec{y} = (y_1, \dots, y_k) \in [n]^k$ and $q \in [2^{k\ell}]$ in binary, the condition $\mathrm{val}_n(\vec{y}) = q$ holds iff:
   - for $k = 1$: $y_1 = q$ (length $1$, width $2$);
   - for $k \ge 2$: there exist $S_2, \dots, S_{k-1} \in [2^{k\ell}]$ such that (setting $S_1 := y_1$ and $S_k := q$)
     $$\bigwedge_{i=2}^{k} \big(S_{i-1} \cdot n + y_i = S_i\big).$$
   Since $n < 2^\ell$ and $y_i < n < 2^\ell$, each conjunct satisfies $S_{i-1}, S_i \in [2^{k\ell}]$ and $n, y_i \in [2^\ell]$ and is verified by Lemma 4.1 (width $O(\log n)$, length $O(\log^2 n)$); composing $k - 1$ conjuncts via Case 3 and quantifying over $k - 2$ tuples $(S_2, \dots, S_{k-1}) \in ([2^{k\ell}])^{k-2}$ via Case 4 (with $N_{\mathrm{rng}} = N_{\mathrm{pow}} = 2^{k\ell}$) yields a `DLOGTIME`-uniform unconditional BP $P_{\mathrm{eq}, k}(n, \vec{y}, q)$ of exact power-of-2 length $n^{O(k^2)}$ and exact power-of-2 width $O(\log n)$.

6. **Oracle quantifier $\psi(\vec{x}) \equiv [B](\vec{z};\, \lambda \vec{y}.\, \psi_1(\vec{x}, \vec{y}))$** (with $\vec{z}, \vec{y} \in [n]^k$):
   Let $M_{\max} := (n')^k = 2^{k\ell} > n^k$. Set
   $$L_{\mathrm{pad}} := 2^{\lceil \log_2 C_B \rceil + c_B k \ell} = n^{O(1)}, \qquad W_{\mathrm{pad}} := 2^{\lceil \log_2 C_B \rceil + k_B \lceil \log_2(k\ell + 1) \rceil} = \log^{O(1)} n.$$
   Then for **every** $1 \le \hat{m} < M_{\max}$, we have $L_B(\hat{m}) \le C_B \hat{m}^{c_B} \le L_{\mathrm{pad}}$ and $W_B(\hat{m}) \le C_B (\lceil \log_2(\hat{m} + 2) \rceil)^{k_B} \le C_B (k\ell + 1)^{k_B} \le W_{\mathrm{pad}}$; thus every $P_{B, \hat{m}}$ pads (by trailing identity columns for $\tau \ge L_B(\hat{m})$) to exact length $L_{\mathrm{pad}}$ and width $W_{\mathrm{pad}}$.

   For a fixed binary candidate length $\hat{m} \in \{1, \dots, M_{\max} - 1\}$ and a fixed step $\tau \in [L_B(\hat{m})]$ of $P_{B, \hat{m}}$, let $p = p(\hat{m}, \tau) \in \{1, \dots, \hat{m}\}$ be the input bit queried by $P_{B, \hat{m}}$ at column $\tau$ (computed in `DLOGTIME` from binary $\hat{m}$ and $\tau$). The $p$-th bit of the oracle input string is the truth value of
   $$\theta(\vec{x}, p) \;:=\; \exists \vec{y} \in [n]^k \;\Big(\mathrm{EQ\_IDX}_k(n, \vec{y}, p - 1) \;\wedge\; \psi_1(\vec{x}, \vec{y})\Big).$$
   By Steps 3, 4, 5 and the induction hypothesis for $\psi_1$, $\theta(\vec{x}, p)$ is computed by a `DLOGTIME`-uniform layer-oblivious BP $P_{\theta, n, \vec{x}, p}$ of exact power-of-2 length $L_\theta = n^{O(1)}$ and exact power-of-2 width $W_\theta = \log^{O(1)} n$ (independent of $\vec{x}, p$).

   We assemble the BP for $[B](\vec{z}; \lambda \vec{y}. \psi_1)$ over all candidate lengths $\hat{m} \in [M_{\max}]$:
   - **Evaluating $P_{B, \hat{m}}$ for a given binary $\hat{m} \in \{1, \dots, M_{\max} - 1\}$:** Take length $L_{\mathrm{pad}} \cdot L_\theta$ (columns indexed by $(\tau, \sigma) \in [L_{\mathrm{pad}}] \times [L_\theta]$) and width $W_{\mathrm{pad}} \cdot W_\theta$, encoding state $(u, v) \in [W_{\mathrm{pad}}] \times [W_\theta]$ as $u \cdot W_\theta + v$ (so $(0, 0) = 0$ and $(0, 1) = 1$):
     - For $\tau < L_B(\hat{m})$:
       - On $\sigma < L_\theta - 1$, run $P_{\theta, n, \vec{x}, p(\hat{m}, \tau)}$ on the second coordinate $v$ while fixing $u$.
       - On $\sigma = L_\theta - 1$, query the bit $X_q$ of $P_{\theta, n, \vec{x}, p(\hat{m}, \tau)}$'s final column: for each $b \in \{0, 1\}$, compute $r_b := \delta_{P_\theta}(L_\theta - 1, v, b) \in \{0, 1\}$ and $u_b := \delta_{P_{B, \hat{m}}}(\tau, u, r_b)$ (both in `DLOGTIME`!); if $\tau < L_{\mathrm{pad}} - 1$, map $(u, v) \xrightarrow{b} (u_b, 0)$, and if $\tau = L_{\mathrm{pad}} - 1$, map $(u, v) \xrightarrow{b} (0, 1)$ if $u_b = 1$ and $(0, 0)$ if $u_b = 0$.
     - For $L_B(\hat{m}) \le \tau < L_{\mathrm{pad}}$ (trailing identity columns): all columns are identity except the very last column $(\tau = L_{\mathrm{pad}} - 1, \sigma = L_\theta - 1)$, which maps $(u, 0) \mapsto (0, 1)$ if $u = 1$ and $(0, 0)$ otherwise.
   - For $\hat{m} = 0$: unconditional identity for all columns except the last, which maps $(0, 0) \mapsto (0, c_\varepsilon)$.
   - **Dispatching over $\hat{m} \in [M_{\max}]$:** Since $\hat{m} = \mathrm{val}_n(\vec{z})$ holds for a unique $\hat{m} \in [M_{\max}]$,
     $$[B](\vec{z}; \lambda \vec{y}. \psi_1(\vec{x}, \vec{y})) \;\Longleftrightarrow\; \exists \hat{m} \in [M_{\max}]\; \Big(\mathrm{EQ\_IDX}_k(n, \vec{z}, \hat{m}) \;\wedge\; \big(P_{B, \hat{m}}\text{ accepts }\theta(\vec{x}, \cdot)\big)\Big).$$
     Evaluating the conjunction via Case 3 and the existential quantifier over $\hat{m} \in [M_{\max}]$ via Case 4 yields a `DLOGTIME`-uniform layer-oblivious BP of exact power-of-2 length $M_{\max} \cdot 2 \max(L_{\mathrm{eq}, k}, L_{\mathrm{pad}} L_\theta) = n^{O(1)}$ and exact power-of-2 width $4 \max(W_{\mathrm{eq}, k}, W_{\mathrm{pad}} W_\theta) = \log^{O(1)} n$. (For fixed oracle length $m = n^k$, simply check $\hat{m} = n^k$ via $S_0 = 1$, $S_i = S_{i-1} \cdot n$ for $i = 1, \dots, k$ in the same manner.)

Since the sentence $\varphi$ has fixed constant syntactic size and $0$ free variables, the resulting family $\{P_{\varphi, n}\}$ belongs to $\mathsf{PLWBP}_{\mathrm{obliv}}$. $\square$

### 4.3 Strictly One-Way Oblivious Simulation of $\mathsf{PLWBP}_{\mathrm{unif}}$

For completeness (and to ensure strict obliviousness on *all* binary inputs, including malformed ones, with exact space matching between $n$ and $N$), we prove the converse link of Theorem 1.1 explicitly.

**Theorem 4.3.** *$\mathsf{PLWBP}_{\mathrm{unif}} \subseteq \mathrm{FO}_m(\mathrm{obliv\text{-}DSPACE}(\log\log n))$, where the target machine is strictly one-way `DLOGTIME`- and `FO`-oblivious over $\{0, 1\}^*$ with endmarker-delimited space $s_{\mathrm{comp}}(N) := \max\!\big(1,\, \lceil \log_2(\max(1, \lceil \log_2 N \rceil)) \rceil\big)$.*

*Proof.* Let $A \in \mathsf{PLWBP}_{\mathrm{unif}}$ be accepted by a `DLOGTIME`-uniform leveled BP $\{P_n\}$ of length $L_0(n) \le n^{c_2}$ and width $w_0(n) \le (\log_2 n)^{c_1}$ (for $n \ge n_0$, where $c_1, c_2 \ge 1$ are integers). Without loss of generality (adding one final collapse column if needed, absorbed into $n^{c_2}$), $P_n$ starts at vertex $0$ and ends at vertex $1$ iff $x \in A$ and at vertex $0$ iff $x \notin A$. Note that $s_{\mathrm{comp}}(N)$ is well-defined for every integer $N \ge 1$ (with $s_{\mathrm{comp}}(1) = 1$, avoiding any undefined $\log_2 \log_2 1$, and $s_{\mathrm{comp}}(2^{2^m}) = m$ for all $m \ge 1$).

Choose integer constant $c_3 := c_2 + 2$, and let $m_0(c_1) \ge 2$ be large enough that $2 c_1 m + \lceil \log_2(2 c_1 m) \rceil \le 2^m$ for all $m \ge m_0(c_1)$. Define
$$m(n) \;:=\; \big\lceil \log_2\big(c_3 \cdot \lceil \log_2 n \rceil\big) \big\rceil \qquad (n \ge 2).$$
Since $2^{2 c_1 m(n)} \cdot 2 c_1 m(n) = O((\log_2 n)^{2 c_1} \log\log n) = o(n^2)$, choose $n_1 \ge \max(n_0, 16, 2^{2 c_3})$ large enough that for all $n \ge n_1$: (a) $m(n) \ge m_0(c_1)$, and (b) $2^{2 c_1 m(n)} \cdot 2 c_1 m(n) \le n^2$. For $n \ge n_1$, define:
$$N(n) := 2^{2^{m(n)}}, \qquad k(m) := \lceil \log_2(c_1 m) \rceil, \qquad b(m) := 2^{k(m)}, \qquad w(m) := 2^{b(m)}.$$
Verify the exact parameter relations for all $n \ge n_1$:
1. *Exact polynomial bounds and `DLOGTIME`-computability of $m(n)$:* Using $2^{\lceil \log_2 X \rceil} < 2 X$ (for all $X \ge 1$) and $\lceil \log_2 n \rceil < \log_2(2n)$ (for all $n \ge 1$), we have
   $$c_3 \log_2 n \;\le\; c_3 \lceil \log_2 n \rceil \;\le\; 2^{m(n)} \;<\; 2 c_3 \lceil \log_2 n \rceil \;<\; 2 c_3 \log_2(2n),$$
   whence
   $$n^{c_3} \;\le\; N(n) = 2^{2^{m(n)}} \;<\; (2n)^{2 c_3} \;=\; 2^{2 c_3} n^{2 c_3} \;\le\; n^{2 c_3 + 1}$$
   (as $n \ge 2^{2 c_3}$), and $s_{\mathrm{comp}}(N(n)) = \lceil \log_2(2^{m(n)}) \rceil = m(n)$ **exactly** (since $m(n) \ge m_0(c_1) \ge 2$). Crucially, $m(n)$ is genuinely `DLOGTIME`-computable from binary $n$: computing $\lceil \log_2 n \rceil = \mathrm{bit\_length}(n - 1)$ takes $O(\log n)$ time (yielding an $O(\log\log n)$-bit integer), multiplying by the fixed integer constant $c_3$ via $c_3 - 1$ additions takes $O(\log\log n)$ time, and taking $\lceil \log_2(\cdot) \rceil$ takes $O(\log\log n)$ time—requiring no exact $n^{c_3}$ powering. Likewise $k(m(n))$ and $b(m(n))$ are computed in $O(\log\log n)$ time.
2. *Width coverage:* $c_1 m \le b(m) < 2 c_1 m$, and since $c_3 \ge 3$ we have $m(n) \ge \lceil \log_2 \lceil \log_2 n \rceil \rceil = \lceil \log_2 \log_2 n \rceil$, so $w(m(n)) = 2^{b(m(n))} \ge 2^{c_1 \lceil \log_2 \log_2 n \rceil} \ge (\log_2 n)^{c_1} \ge w_0(n)$.
3. *Exact power-of-2 column padding:* Both $w(m)$ and $b(m)$ are exact powers of $2$, with $b(m) + k(m) \le 2 c_1 m + \lceil \log_2(2 c_1 m) \rceil \le 2^m$ and $w(m) \cdot b(m) \le 2^{2 c_1 m} \cdot 2 c_1 m \le n^2$. Hence $w(m) \cdot b(m)$ divides $N(n) = 2^{2^m}$, $L_0(n) \cdot w(m) \cdot b(m) \le n^{c_2 + 2} = n^{c_3} \le N(n)$, and $L_{\mathrm{pad}}(n) := N(n) / (w(m) \cdot b(m))$ is an exact power of $2$ with $L_{\mathrm{pad}}(n) \ge L_0(n)$.

**The $\mathrm{FO}$-many-one reduction $f : \{0, 1\}^n \to \{0, 1\}^{N(n)}$.** Pad $P_n$ to width $w = w(m(n))$ (mapping unused states $j \ge w_0(n)$ to $0$) and length $L_{\mathrm{pad}}(n)$ (appending identity columns $f_t(j) = j$ for $t \ge L_0(n)$). For $x \in \{0, 1\}^n$, let $f_t : [w] \to [w]$ be the column-$t$ transition function induced by $x$ (where $f_t(j) = \delta_{x_{p(t, j)}}(t, j)$ for $t < L_0(n)$ and $f_t(j) = j$ for $t \ge L_0(n)$). Define $f(x) \in \{0, 1\}^{N(n)}$ to be the concatenation, over $t = 0, \dots, L_{\mathrm{pad}} - 1$ and $j = 0, \dots, w - 1$, of the $b$-bit binary encoding $\mathrm{bin}_b(f_t(j))$ (LSB first). Because $m(n)$, $k(m)$, and $b = 2^{k(m)}$ are `DLOGTIME`-computable and $w = 2^b$, $b = 2^{k(m)}$ are exact powers of $2$, given binary $(n, q)$ with $q \in [N(n)]$, bit $q$ of $f(x)$ corresponds via a single linear bit-slicing pass to $u = q \bmod b$, $j = (q \gg k(m)) \bmod w$, and $t = q \gg (k(m) + b)$, and is computed directly from $P_n$'s `DLOGTIME` oracle and a single query to $x_{p(t, j)}$; hence $(n, q) \mapsto f(x)_q$ is genuinely `DLOGTIME`-computable. In the descriptive $\mathrm{FO}_m$ presentation where output positions $q \in [N(n)]$ are represented as base-$n$ $(2 c_3 + 1)$-tuples $\vec{q} \in [n]^{2 c_3 + 1}$ (since $N(n) \le n^{2 c_3 + 1}$), converting $\vec{q}$ to its $O(\log n)$-bit binary encoding $q = \mathrm{val}_n(\vec{q})$ uses a constant number of additions and multiplications on $O(\log n)$-bit numbers—which are $\mathrm{FO}[<,+,\times,\mathrm{BIT}]$-definable via `HAB02`, Theorem 5.1 (since `DLOGTIME`-uniform $\mathrm{TC}^0$ arithmetic on $O(\log n)$-bit operands embeds directly into $\mathrm{FO}[<,+,\times,\mathrm{BIT}]$ over $[n]$)—after which the `DLOGTIME` evaluation of $f(x)_q$ is directly $\mathrm{FO}[<,+,\times,\mathrm{BIT}]$-definable (Immerman 1999; `HAB02`, §2.3). (For $n < n_1$, map $x \in A$ to `1` and $x \notin A$ to `0`, both of length $N = 1$, where $s_{\mathrm{comp}}(1) = 1 < m_0(c_1)$.)

**The strictly one-way `DLOGTIME`- and `FO`-oblivious $\mathrm{DSPACE}(\log\log N)$ machine $M_{\mathrm{comp}}$.** On any binary input $y \in \{0, 1\}^N$ ($N \ge 1$), $M_{\mathrm{comp}}$ has $m = s_{\mathrm{comp}}(N)$ endmarker-delimited worktape cells $1, \dots, m$ (between $\vdash_w$ at cell $0$ and $\dashv_w$ at cell $m + 1$) over a constant-size alphabet $\Gamma_{\mathrm{comp}}$ packing $C := 2 c_1$ sub-cells per tape cell. Cells $1, \dots, m$ thus provide $C m = 2 c_1 m$ sub-cells indexed by $u = (c - 1) C + o \in [C m]$ ($c \in \{1, \dots, m\}$, $o \in [C]$). $M_{\mathrm{comp}}$ keeps the current sub-cell offset $o \in [C]$ in its finite control and steps **1 sub-cell per TM step**: advancing right ($u \mapsto u + 1$) increments $o \leftarrow o + 1$ with physical worktape move $0$ if $o < C - 1$, or wraps $o \leftarrow 0$ with physical move $+1$ if $o = C - 1$; advancing left ($u \mapsto u - 1$) decrements $o \leftarrow o - 1$ with physical move $0$ if $o > 0$, or wraps $o \leftarrow C - 1$ with physical move $-1$ if $o = 0$. Each sub-cell carries $10$ binary tracks—six active-phase tracks (`start_mark`, `end_mark`, `cur`, `next`, `j`, `pos_mark`) and four initialization scratch tracks (`tape_last`, `a_bit`, `c_bit`, `t_bit`), with the initial blank $\sqcup$ identified with all zeros—giving constant alphabet size $|\Gamma_{\mathrm{comp}}| = 2^{10 C} = 2^{20 c_1} = O(1)$.

- *Phase 0 & Explicit $O(m^2) = o(\log N)$ Initialization on cell $0$ ($\vdash$):* Starting at configuration $\tau = 0$ on $(\text{input } 0, \text{work } 0)$ ($\vdash_w$), walk right on the worktape up to $m_0 := m_0(c_1)$ cells while holding the input head at $0$:
  - *Small-$m$ branch ($m < m_0$, finitely many $N \le 2^{2^{m_0 - 1}}$, including $N = 1$):* $\dashv_w$ is encountered at worktape cell $m + 1 \le m_0$ at step $\tau = m + 1$. On that transition ($\tau = m + 1 \to m + 2$), move the input head right to cell $1$ (`work_dir = 0`), then advance the input head right by $+1$ per TM step through cell $N + 1$ ($\dashv$), recording $y_1$ at cell $1$ and whether cell $2$ is $\dashv$. Upon scanning $\dashv$ at $\tau = m + N + 2$, enter $q_{\mathrm{acc}}$ iff $N = 1 \wedge y_1 = 1$ (else $q_{\mathrm{rej}}$) with `input_dir = 0`. Thus for every $y \in \{0, 1\}^N$ with $m < m_0$, $M_{\mathrm{comp}}$ halts at exact uniform step $T(N) = m + N + 3$ with $\mathrm{pos}(N, \tau) = 0$ for $\tau \le m + 1$, $\mathrm{pos}(N, \tau) = \tau - (m + 1)$ for $m + 2 \le \tau \le m + N + 2$, and $\mathrm{pos}(N, m + N + 3) = N + 1$.
  - *Main branch ($m \ge m_0$, so $C m \ge 4$ and $b(m) = 2^{k(m)} \ge 2$):* Cell $m_0$ holds $\sqcup$, so walk left $m_0 - 1$ steps back to cell $1$, offset $o = 0$ (sub-cell $u = 0$), finishing Phase 0 in exactly $2 m_0 - 1$ steps. Next, use the exact identity
    $$b(m) \;=\; 2^{\lceil \log_2(c_1 m) \rceil} \;=\; \max\big\{2^r : 2^r < 2 c_1 m\big\} \;=\; \max\big\{2^r : 2^r < C m\big\}$$
    (valid for every integer $c_1 m \ge 1$) to mark sub-cells $0$ and $b(m) - 1$ by deterministic fixed-sweep unary doubling while keeping the input head on cell $0$:
    1. *Phase 1a (boundary marking, exact $2 C m + 1$ steps):* Starting at $u = 0$, set `start_mark = end_mark = a_bit = pos_mark = 1` on sub-cell $0$ (representing initial unary block length $P = 1$) and step right $1$ sub-cell per TM step across all $C m$ sub-cells until stepping onto cell $m + 1$ ($\dashv_w$) ($C m$ steps); step left $1$ step onto sub-cell $C m - 1$ ($1$ step); write `tape_last = 1` on sub-cell $C m - 1$ and step left $1$ sub-cell per step back to `start_mark = 1` ($u = 0$), staying in place at $u = 0$ on the $C m$-th step ($C m$ steps).
    2. *Phase 1b (fixed-sweep unary doubling, exact $2 C m(C m - 1)$ steps):* Maintaining the invariant that `a_bit = 1` on $0, \dots, P - 1$ and `end_mark = 1` at $P - 1$ (initially $P = 1 < C m$), execute a sequence of **Token Steps**, each consisting of one full L$\to$R sweep ($0 \to C m - 1$, stopping in place at `tape_last = 1`, exact $C m$ steps) followed by one full R$\to$L sweep ($C m - 1 \to 0$, stopping in place at `start_mark = 1`, exact $C m$ steps):
       - *L$\to$R sweep:* Find the leftmost sub-cell with `a_bit = 1, c_bit = 0`, write `c_bit = 1`, and store finite-control bit $\mathrm{is\_last} \leftarrow \mathtt{end\_mark}$. Continuing right, find the leftmost sub-cell with `a_bit = 0, t_bit = 0`: if `tape_last = 1`, set finite-control flag $\mathrm{overflow} \leftarrow 1$ (so $2 P \ge C m$); else write `t_bit = 1` and continue idly until `tape_last = 1`.
       - *R$\to$L sweep:* (i) If $\mathrm{overflow} = 1$, clear `c_bit = t_bit = 0` across all sub-cells, and on the final step (`start_mark = 1`, $u = 0$) stay at $u = 0$ on the worktape, advance the **input head right by $+1$** to cell $1$, and enter the active phase (with `start_mark = pos_mark = 1` at $u = 0$, `end_mark = 1` preserved at $u = P - 1 = b(m) - 1$, and `cur = next = j = 0`). (ii) If $\mathrm{overflow} = 0$ and $\mathrm{is\_last} = 0$, walk idly back to $u = 0$ for the next Token Step. (iii) If $\mathrm{overflow} = 0$ and $\mathrm{is\_last} = 1$ (all $P$ tokens copied strictly before `tape_last`, so $2 P < C m$), clear `end_mark = c_bit = 0`, promote every `t_bit = 1` cell to `a_bit = 1, t_bit = 0`, and set `end_mark = 1` on the first (rightmost) `t_bit = 1` cell encountered (sub-cell $2 P - 1$), returning to $u = 0$ to start the doubling round for $2 P$.
       - *Exact step count of Phase 1b:* Succeeding rounds $P = 1, 2, 4, \dots, b(m)/2$ perform $\sum_{r=0}^{k(m)-1} 2^r = b(m) - 1$ Token Steps (filling sub-cells $1, \dots, b(m) - 1$). The unique failing round $P = b(m)$ satisfies $b(m) < C m \le 2 b(m)$, so its token $i = C m - 1 - b(m) \in [b(m)]$ hits `tape_last = 1` at sub-cell $C m - 1$ after $C m - b(m)$ Token Steps. Thus Phase 1b executes **exactly** $(b(m) - 1) + (C m - b(m)) = C m - 1$ Token Steps (the $b(m)$ terms cancel identically!), taking $(C m - 1) \cdot 2 C m = 2 C^2 m^2 - 2 C m$ TM steps.
    Summing Phases 0, 1a, and 1b yields the **exact closed-form initialization time**
    $$T_{\mathrm{init}}(m) \;=\; (2 m_0 - 1) + (2 C m + 1) + (2 C^2 m^2 - 2 C m) \;=\; 8 c_1^2 m^2 + 2 m_0(c_1) \;=\; \Theta(m^2) \;=\; o(\log N).$$

- *Active Phase (scanning each input cell $p = 1, 2, \dots, N$ in exact $T_{\mathrm{step}}(m) = 8 b(m)$ TM steps):* $M_{\mathrm{comp}}$ arrives at input cell $p$ with the worktape head at sub-cell $u = 0$ (`start_mark = 1`) in state `(SWEEP1, eq = 1)`. For each input bit $y_p \in \{0, 1\}$, it executes **8 directional sweeps** across sub-cells $0, 1, \dots, b(m) - 1$ (where $b = b(m) \ge 2$). Each L$\to$R sweep begins at $u = 0$, advances $+1$ sub-cell per TM step while `end_mark = 0`, and on its $b$-th step (`end_mark = 1`, $u = b - 1$) stays in place (`work_dir = 0`, $o$ unchanged) and transitions to the next sweep; symmetrically, each R$\to$L sweep begins at $u = b - 1$, advances $-1$ sub-cell per TM step while `start_mark = 0`, and on its $b$-th step (`start_mark = 1`, $u = 0$) stays in place and transitions to the next sweep. Consequently, **every sweep takes exact $b$ TM steps with zero overshoot onto $\vdash_w$ or $\dashv_w$**:
  1. *(Sweep 1, L$\to$R, $0 \to b - 1$, $b$ steps):* Compare `j` with `cur` bit-by-bit, setting finite-control flag $\mathrm{eq} \leftarrow 0$ if `j[u] != cur[u]`.
  2. *(Sweep 2, R$\to$L, $b - 1 \to 0$, $b$ steps):* At the unique sub-cell with `pos_mark = 1`, if $\mathrm{eq} = 1$, write the scanned input bit $y_p$ into `next`.
  3. *(Sweep 3, L$\to$R, $0 \to b - 1$, $b$ steps):* Advance `pos_mark` one sub-cell right: if finite-control flag $\mathrm{place\_next} = 1$, write `pos_mark = 1` and clear $\mathrm{place\_next} \leftarrow 0$; else if `pos_mark = 1`, clear `pos_mark = 0` and set $\mathrm{place\_next} \leftarrow 1$ if `end_mark = 0`, or $\mathrm{wrap}_u \leftarrow 1$ if `end_mark = 1` ($u = b - 1$).
  4. *(Sweep 4, R$\to$L, $b - 1 \to 0$, $b$ steps):* On arriving at `start_mark = 1` ($u = 0$), if $\mathrm{wrap}_u = 1$, write `pos_mark = 1`; initialize finite-control $\mathrm{carry} \leftarrow \mathrm{wrap}_u$.
  5. *(Sweep 5, L$\to$R, $0 \to b - 1$, $b$ steps):* Add $\mathrm{carry}$ to `j` bit-by-bit (LSB-first modulo $2^b$); at `end_mark = 1`, record carry-out in finite-control flag $\mathrm{wrap}_j \leftarrow \mathrm{carry}$.
  6. *(Sweep 6, R$\to$L, $b - 1 \to 0$, $b$ steps):* If $\mathrm{wrap}_j = 1$, copy `next` into `cur` and reset `next` to $0$ across all $b$ sub-cells; otherwise leave both unchanged.
  7. *(Sweep 7, L$\to$R, $0 \to b - 1$, $b$ steps — idle padding):* Traverse $0 \to b - 1$ without modifying tracks.
  8. *(Sweep 8, R$\to$L, $b - 1 \to 0$, $b$ steps — idle padding + input-head advance):* Traverse $b - 1 \to 0$ without modifying tracks; on its final step (`start_mark = 1`, $u = 0$), keep the worktape head at $u = 0$, **advance the input head right by $+1$** to cell $p + 1$, and transition to `(SWEEP1, eq = 1)`.

  The per-input-bit step count is therefore the **exact power of $2$**:
  $$T_{\mathrm{step}}(m) \;=\; 8 \cdot b(m) \;=\; 2^{k(m) + 3} \;=\; 2^{\lceil \log_2(c_1 m) \rceil + 3}.$$

- *Uniform Termination Scan on cell $N + 1$ ($\dashv$, exact $b(m)$ TM steps):* At step $\tau = T_{\mathrm{init}}(m) + 8 b(m) N$, $M_{\mathrm{comp}}$ arrives at input cell $N + 1$ ($\dashv$) in state `(SWEEP1, eq = 1)` at $u = 0$. Seeing $\dashv$, it performs one full L$\to$R sweep across all $b$ sub-cells $0, 1, \dots, b - 1$ with `input_dir = 0`, initializing finite-control flag $\mathrm{ok} \leftarrow \mathtt{cur}[0]$ at $u = 0$ and setting $\mathrm{ok} \leftarrow 0$ whenever $\mathtt{cur}[u] = 1$ for $1 \le u \le b - 1$—with **no early exit** on mismatching bits. On the $b$-th step (`end_mark = 1`, $u = b - 1$), it transitions to $q_{\mathrm{acc}}$ if $\mathrm{ok} = 1$ and to $q_{\mathrm{rej}}$ otherwise (with `input_dir = 0`). Thus $M_{\mathrm{comp}}$ halts at the **identical step**
  $$T(N) \;=\; T_{\mathrm{init}}(m) + 8 b(m) \cdot N + b(m)$$
  for **every** $y \in \{0, 1\}^N$ (well-formed or malformed).

**Exact Closed-Form Head Clock (`DLOGTIME`- and `FO`-Obliviousness).** For every $N$ with $m = s_{\mathrm{comp}}(N) \ge m_0(c_1)$ and every step $\tau \in \{0, 1, \dots, T(N)\}$, $M_{\mathrm{comp}}$'s input head scans cell
$$\mathrm{pos}(N, \tau) \;=\; \begin{cases} 0 & \text{if } 0 \le \tau < T_{\mathrm{init}}(m), \\[4pt] 1 + \Big(\big(\tau - T_{\mathrm{init}}(m)\big) \gg \big(\lceil \log_2(c_1 m) \rceil + 3\big)\Big) & \text{if } T_{\mathrm{init}}(m) \le \tau < T_{\mathrm{init}}(m) + 8 b(m) N, \\[4pt] N + 1 & \text{if } T_{\mathrm{init}}(m) + 8 b(m) N \le \tau \le T(N), \end{cases}$$
which is nondecreasing in $\tau$ (strictly one-way). Given binary $(N, \tau)$ with $\tau \le T(N)$ (total length $O(\log N)$): computing $m = s_{\mathrm{comp}}(N)$ takes $O(\log N)$ time (two $\mathrm{bit\_length}$ passes), yielding an $O(\log\log\log N)$-bit integer; if $m < m_0(c_1)$, the piecewise-linear formula above takes $O(\log N)$ time; if $m \ge m_0(c_1)$, computing $k(m) = \lceil \log_2(c_1 m) \rceil$, $b(m) = 2^{k(m)}$, and $T_{\mathrm{init}}(m) = 8 c_1^2 m^2 + 2 m_0(c_1)$ on $O(\log\log\log N)$-bit integers takes $O((\log m)^2) = o(\log N)$ time, and evaluating $T(N)$ and $\mathrm{pos}(N, \tau)$ requires only addition, subtraction, comparison, and a bit-shift by $k(m) + 3$ on $O(\log N)$-bit integers—running in deterministic $O(\log N)$ time (`DLOGTIME`) and directly definable in $\mathrm{FO}[<,+,\times,\mathrm{BIT}]$. Finally, $M_{\mathrm{comp}}$ uses $s_{\mathrm{comp}}(N)$ worktape cells, and on $y = f(x)$ it computes $f_{L_{\mathrm{pad}}-1}(\dots f_1(f_0(0)) \dots)$, accepting iff $x \in A$. $\square$

### 4.4 Proof of Theorem 1.1 (Main Theorem)

*Proof of Theorem 1.1.* We verify the cyclic chain of inclusions:
$$\mathsf{PLWBP}_{\mathrm{obliv}} \;\subseteq\; \mathsf{PLWBP}_{\mathrm{unif}} \;\subseteq\; \mathrm{FO}_m\big(\mathrm{obliv\text{-}DSPACE}(\log\log n)\big) \;\subseteq\; \mathrm{FO}_m\big(\mathrm{DSPACE}(\log\log n)\big) \;\subseteq\; \mathrm{FO}_T\big(\mathrm{DSPACE}(\log\log n)\big) \;\subseteq\; \mathsf{PLWBP}_{\mathrm{obliv}}.$$
The first, third, and fourth inclusions hold by definition. The second inclusion is Theorem 4.3. For the fifth inclusion, let $A \in \mathrm{FO}_T(B)$ with $B \in \mathrm{DSPACE}(\log\log n)$. By Corollary 3.2, $B \in \mathsf{PLWBP}_{\mathrm{obliv}}$. By Theorem 4.2, $A \in \mathrm{FO}_T(B) \subseteq \mathsf{PLWBP}_{\mathrm{obliv}}$. Hence all five classes coincide. $\square$

---

## 5. Circuit-Depth Upper Bound, $\mathrm{L}$-Completeness Barrier, and Comparison with Related Models

### 5.1 Unbounded Fan-In Circuit Depth $O(\log n / \log\log n)$

**Theorem 5.1.** *$\mathrm{FO}_T(\mathrm{DSPACE}(\log\log n)) = \mathsf{PLWBP}_{\mathrm{obliv}} \subseteq \mathrm{DLOGTIME\text{-}uniform\ AC}\!\left[O\!\left(\frac{\log n}{\log\log n}\right)\right]$.*

*Proof.* By Theorem 1.1, let $A \in \mathsf{PLWBP}_{\mathrm{obliv}}$ be decided by a `DLOGTIME`-uniform layer-oblivious leveled Boolean BP $\{P_n\}$ of exact power-of-2 length $L = 2^M \le n^c$ and exact power-of-2 width $w = 2^b$ with $1 \le b \le k \lceil \log_2 \log_2 n \rceil$ (for $n \ge n_0$, chosen large enough that $\lceil \log_2 n \rceil / b \ge 2$). Set
$$q := \left\lfloor \frac{\lceil \log_2 n \rceil}{b} \right\rfloor \ge 2, \qquad a := \lfloor \log_2 q \rfloor \ge 1, \qquad R := 2^a, \qquad D := \left\lceil \frac{M}{a} \right\rceil.$$
Since $q \ge \frac{1}{2} \frac{\lceil \log_2 n \rceil}{b}$ (as $\lfloor x \rfloor \ge x/2$ for all $x \ge 2$) and $R = 2^{\lfloor \log_2 q \rfloor} > q/2$, we have
$$\frac{\log_2 n}{4b} \;<\; R \;\le\; q \;\le\; \frac{\lceil \log_2 n \rceil}{b},$$
so $R \cdot b \le \lceil \log_2 n \rceil$ and $R = \Omega(\log n / \log\log n)$ (up to $O(\log n)$ if $b = o(\log\log n)$), yielding $D = \lceil M / \log_2 R \rceil = O(\log n / \log\log n)$. Pad $P_n$ with trailing identity columns to exact length $R^D = 2^{a D} < R \cdot L = O(n^{c+1})$.

Construct a balanced $R$-ary composition tree of height $D$ over the $R^D$ columns of $P_n$. For each depth $d \in \{0, \dots, D\}$, node index $\alpha \in [R]^d$ (a $da$-bit string), and state pair $(u, v) \in [w]^2$, introduce a gate $G(d, \alpha, u, v)$ computing whether $P_n$ transitions from state $u$ at the start of interval $(d, \alpha)$ to state $v$ at the end of interval $(d, \alpha)$:
- *Leaves ($d = D$, column $t = \alpha \in [R^D]$):* $G(D, t, u, v) = \big(\neg x_{p(t)} \wedge [\delta_0(t, u) = v]\big) \vee \big(x_{p(t)} \wedge [\delta_1(t, u) = v]\big)$, depth $2$.
- *Internal nodes ($d < D$):*
  $$G(d, \alpha, u, v) \;=\; \bigvee_{\vec{s} = (s_1, \dots, s_{R-1}) \in [w]^{R-1}} \;\bigwedge_{i=0}^{R-1} G\big(d + 1,\; \alpha \cdot i,\; s_i,\; s_{i+1}\big), \qquad (s_0 := u,\; s_R := v).$$
- *Output gate:* $\bigvee_{v \in F_n} G(0, \varepsilon, v_{\mathrm{start}}, v)$.

*Size and depth:* Each $\mathrm{OR}$ gate has fan-in $w^{R - 1} = 2^{b(R - 1)} < 2^{b R} \le 2^{\lceil \log_2 n \rceil} < 2n$, and each $\mathrm{AND}$ gate has fan-in $R \le \lceil \log_2 n \rceil$. The tree has $< 2 R^D = O(n^{c+1})$ nodes, each holding $w^2(1 + w^{R-1}) = O(n \log^{2k} n)$ gates, so total size is $O(n^{c+2} \log^{2k} n) = n^{O(1)}$. Total depth is $2D + 3 = O(\log n / \log\log n)$.

*`DLOGTIME`-uniformity:* Every gate name is a fixed-width tuple of $O(\log n)$ bits: $\alpha$ has $da \le M + a = O(\log n)$ bits, $(u, v)$ has $2b = O(\log\log n)$ bits, and $\vec{s} = (s_1, \dots, s_{R-1}) \in [w]^{R-1}$ has $(R - 1) b \le \lceil \log_2 n \rceil = O(\log n)$ bits. Given two gate names $(g_1, g_2)$, verifying parent–child incidence checks either equality of $(d, \alpha, u, v)$ (for `OR` $\to$ `AND`) or, for an `AND` $\to$ `OR` edge between parent $(d, \alpha, u, v, \vec{s})$ and child $(d + 1, \alpha \cdot i, s'_0, s'_1)$, extracts the $a$-bit suffix $i \in [R]$ of the child's path and verifies $s'_0 = s_i$ and $s'_1 = s_{i+1}$, where the endpoints $s_0 := u$ and $s_R := v$ are read directly from $(u, v)$ and each internal coordinate $s_r$ ($1 \le r \le R - 1$) sits at bit-offset $(r - 1) \cdot b$ inside $\vec{s}$ (computing $(r - 1) \cdot b$ by multiplying two $O(\log\log n)$-bit numbers in $O((\log\log n)^2) = o(\log n)$ time and extracting the $b$-bit slices in a single linear scan of $O(\log n)$ bits). All queries run in $O(\log n)$ time. $\square$

**Corollary 5.2 (Answer to Allender–Barrington's $\mathrm{L}$-Completeness Question).** *There exists an $\mathrm{L}$-complete language in $\mathrm{FO}_T(\mathrm{DSPACE}(\log\log n))$ (in particular, a non-oblivious $\mathrm{DSPACE}(\log\log n)$ machine can solve an $\mathrm{L}$-complete problem up to $\mathrm{FO}$-reductions) if and only if $\mathrm{L} = \mathsf{PLWBP}_{\mathrm{obliv}}$. In particular, any proof that $\mathrm{L} \subseteq \mathrm{FO}_T(\mathrm{DSPACE}(\log\log n))$ yields $\mathrm{L} \subseteq \mathrm{DLOGTIME\text{-}uniform\ AC}[O(\log n / \log\log n)]$.*

*Proof.* Since $\mathrm{DSPACE}(\log\log n) \subseteq \mathrm{L}$ and $\mathrm{L}$ is closed under $\mathrm{FO}$-Turing reductions, we have $\mathsf{PLWBP}_{\mathrm{obliv}} = \mathrm{FO}_T(\mathrm{DSPACE}(\log\log n)) \subseteq \mathrm{L}$. Thus $\mathrm{FO}_T(\mathrm{DSPACE}(\log\log n))$ contains an $\mathrm{L}$-complete problem iff $\mathrm{L} = \mathsf{PLWBP}_{\mathrm{obliv}}$, which by Theorem 5.1 implies $\mathrm{L} \subseteq \mathrm{DLOGTIME\text{-}uniform\ AC}[O(\log n / \log\log n)]$. $\square$

*Remark 5.3 (Nondeterministic analogue).* While our Theorem 2.2 sweep simulation relies on determinism (the macro-trajectory follows a single particle), $r$-ary Shepherdson composition also places **non-oblivious** $\mathrm{NSPACE}(\log\log n)$ inside $\mathrm{DLOGTIME\text{-}uniform\ AC}[O(\log n / \log\log n)]$: partitioning the input into an $r$-ary tree of height $H = \lceil \log_r n \rceil$ with $r = w = \log^k n$, each internal node combines $r$ nondeterministic behavior tables of size $2w \times 2w$ via Boolean reachability on $m = 2(r + 1)w + 2 = O(\log^{2k} n)$ vertices (adding self-loops on exit and halting vertices so reachability in $\le m$ steps equals entry-to-exit reachability). Computing $A^\ell$ for $\ell = \lfloor \frac{\log n}{3k \log\log n} \rfloor$ takes depth $2$ and size $m^2 \cdot m^{\ell - 1} = n^{2/3 + o(1)}$, and $2k + 1$ rounds yield $A^{\ell^{2k+1}}$ with $\ell^{2k+1} = \omega(\log^{2k} n) > m$. Multiplying constant depth $4k + 2$ per level by tree height $H = \frac{\log n}{k \log\log n} + O(1)$ gives total depth $\le (4 + 2/k) \frac{\log n}{\log\log n} + O(1) = O(\log n / \log\log n)$.

### 5.2 Reconciliation with Barrington–Immerman and Hromkovič–Schnitger

1. **Why Barrington–Immerman's non-oblivious non-uniform automata reach $\mathrm{L}$ (Damm–Holzer 1996, `TR00-065` p. 18):** A non-oblivious NUDFA has a two-way input head on $x \in \{0, 1\}^n$ **and** a separate read-only program tape of length $T = \mathrm{poly}(n)$ whose step index $t \in [T]$ changes the transition rule at each step. Viewed as a 2DFA on $x$, its internal state is $(t, q) \in [T] \times Q$, of polynomial size $w_{\mathrm{eff}} = \mathrm{poly}(n)$ rather than $\log^{O(1)} n$. Plugging $w_{\mathrm{eff}} = \mathrm{poly}(n)$ into Theorem 2.2 yields polynomial width (i.e., $\mathrm{L}$), with no conflict. By contrast, a $\mathrm{DSPACE}(\log\log n)$ machine has no external program tape, so its internal state space has size $w = \log^{O(1)} n$ and cannot use its single input head position to transcend $\mathsf{PLWBP}_{\mathrm{obliv}}$.
2. **Why Theorem 1.1 does not contradict Berman (1980), Micali (1981), or Hromkovič–Schnitger (2003):** Berman (1980) and Micali (1981) prove exponential state lower bounds ($w$ vs. $2^{\Omega(w)}$) for simulating a $w$-state 2DFA by a **sweeping 2DFA** directly on the un-reduced input $x$ (from which an exponential separation between 2DFAs and **oblivious 2DFAs** follows via the polynomial oblivious-to-sweeping simulation), whereas Hromkovič–Schnitger (2003) generalize Sipser's lower bound to prove exponential state separations for simulating **1NFAs/2NFAs** by oblivious (and $o(n)$-non-oblivious) 2DFAs directly on $x$. An oblivious 2DFA has fixed state count independent of $n$ and must generate its head trajectory internally without an $\mathrm{FO}$-reduction; generating our $H$-level recursive schedule internally requires storing $\log_2 T_H = \Omega(\log n)$ bits of recursion clock (i.e., $n^{\Omega(1)}$ states, which is $2^{\Omega(w)}$ on witness strings of length $n = 2^{\Theta(w)}$). In Theorem 1.1, the `DLOGTIME`-uniform leveled BP (equivalently, the $\mathrm{FO}$-reduction $f(x)$ of Theorem 4.3) unrolls the recursion clock into the polynomial length $T_H$, leaving only the $O(H r w) = \log^{O(1)} n$ active and parked particle states in the width.

---

## References

- **Allender–Barrington (`TR00-065`, `TR01-033`):** E. Allender and D. A. Mix Barrington, *Uniform Circuits for Division: Consequences and Problems*, Electronic Colloquium on Computational Complexity (`ECCC TR00-065`), 2000; extended abstract with W. Hesse, `ECCC TR01-033`, *Proc. 16th IEEE Conference on Computational Complexity (CCC 2001)*, pp. 150–159, 2001.
- **Berman (1980):** P. Berman, "A note on sweeping automata," *Proc. 7th International Colloquium on Automata, Languages and Programming (ICALP 1980)*, Lecture Notes in Computer Science 85, pp. 91–97, Springer, 1980. DOI: `10.1007/3-540-10003-2_62`.
- **Damm–Holzer (1996):** C. Damm and M. Holzer, "Inductive Counting for Width-Restricted Branching Programs," *Information and Computation* **130**(1):91–99, 1996. DOI: `10.1006/inco.1996.0084`.
- **Hartmanis–Ranjan (1989/1991):** J. Hartmanis and D. Ranjan, "Space bounded computations: Review and new separation results," *Proc. 14th International Symposium on Mathematical Foundations of Computer Science (MFCS '89)*, Lecture Notes in Computer Science 379, pp. 49–66, Springer, 1989, DOI: `10.1007/3-540-51486-4_56`; journal version (with R. Chang): D. Ranjan, R. Chang, and J. Hartmanis, "Space bounded computations: Review and new separation results," *Theoretical Computer Science* **80**(2):289–302, 1991, DOI: `10.1016/0304-3975(91)90391-e`.
- **Hesse–Allender–Barrington (`HAB02`):** W. Hesse, E. Allender, and D. A. Mix Barrington, "Uniform constant-depth threshold circuits for division and iterated multiplication," *Journal of Computer and System Sciences* **65**(4):695–716, 2002. DOI: `10.1016/S0022-0000(02)00025-9`.
- **Hromkovič–Schnitger (2003):** J. Hromkovič and G. Schnitger, "Nondeterminism versus Determinism for Two-Way Finite Automata: Generalizations of Sipser's Separation," *Proc. 30th International Colloquium on Automata, Languages and Programming (ICALP 2003)*, Lecture Notes in Computer Science 2719, pp. 439–451, Springer, 2003. DOI: `10.1007/3-540-45061-0_36`.
- **Immerman (1999):** N. Immerman, *Descriptive Complexity*, Graduate Texts in Computer Science, Springer, New York, 1999. DOI: `10.1007/978-1-4612-0539-5`.
- **Micali (1981):** S. Micali, "Two-way deterministic finite automata are exponentially more succinct than sweeping automata," *Information Processing Letters* **12**(2):103–105, 1981. DOI: `10.1016/0020-0190(81)90012-0`.

