# Strictly Improved Time–Space Tradeoffs for General Reversible Simulation via Direct Reversible Catalytic Tree Evaluation

**Target:** `targets/btv01-0101133-rev-sim-tradeoff` (Buhrman, Tromp, and Vitányi, *Time and Space Bounds for Reversible Simulation*, `arXiv:quant-ph/0101133v2`, ICALP 2001 / *J. Phys. A* 34(35):6821–6830, 2001).

**Resolution Status:** **PARTIAL RESOLUTION / STRICT IMPROVEMENT ON MAIN UPPER-BOUND TRADEOFF.**
We strictly improve the general reversible simulation time–space tradeoff of Buhrman–Tromp–Vitányi (2001, Theorem 1 & Corollary 1) and Ryan Williams (2000, Theorem 3.5), replacing the linear exponent $O(T / 2^{S'/S})$ by its square root $O\!\left(\sqrt{(T/2^{S'/S})\log(T/2^{S'/S})}\right)$ for arbitrary multitape Turing machines (Theorem 1) and $O\!\left(\sqrt{T/2^{S'/S}}\right)$ for single-tape Turing machines (Theorem 2) in BTV01's enlarged-alphabet tape-cell space convention (and with $2^{\Omega(S'/S)}$ in fixed-alphabet bit space). In particular, we break Williams's (2000, Theorem 4.1) barrier—which proved that combining Bennett pebbling with Lange–McKenzie–Tapp (LMT) can never simultaneously improve upon both Bennett (1989) and LMT (2000)—by proving that for every $T$ in $S \cdot \omega(\log S) \le T \le S^2 \cdot 2^{o(\log S)}$, arbitrary $(T, S)$-bounded deterministic computations admit clean reversible simulations using simultaneously sub-Bennett space $S' = o(S \log(T/S))$ and subexponential-in-$S$ time $T' = 2^{o(S)}$, strictly beating all five prior benchmarks simultaneously (Bennett 1989, LMT 2000, Williams 2000, BTV01, and direct composition of Williams 2025 + LMT 2000). Moreover, for multitape TMs our core bridge is **directly reversible without invoking LMT**, constructed explicitly from a reversible catalytic Cook–Mertz tree evaluator over explicit cyclotomic binary extension fields $\mathbb{F}_{2^{2 \cdot 3^a}}$ and a 3-window block computation graph.

**What Remains Open (Explicit Boundary):** Achieving almost-linear time $T' = T^{1+o(1)}$ and almost-linear space $S' = S^{1+o(1)}$ simultaneously; beating $T' = 2^{O(S)}$ in space $S' = o(S \log(T/S))$ when $T \ge S^{2+\Omega(1)}$ (e.g., $T = S^3$ or $T = 2^{\sqrt{S}}$); and proving unconditional non-pebble-game time–space lower bounds beyond BTV01 Theorem 2 and the Frank–Ammer (1998) oracle barrier.

---

## 1. Computational Model, Prior Frontier, and Main Results

### 1.1 Reversible Turing Machines and Clean Simulation (BTV01 §2)

Let $M$ be an arbitrary halting deterministic $p$-tape Turing machine ($p \ge 1$ fixed) over finite tape alphabet $\Sigma$ (containing blank symbol $\sqcup$) and finite state set $Q$ (with initial state $q_{\mathrm{init}}$ and halting state $q_{\mathrm{halt}}$). Following BTV01 (§2 & §5), we assume without loss of generality that once $M$ enters $q_{\mathrm{halt}}$, it idles in place (no head movement, no tape modification), so its $t$-step transition map $\delta^t$ is well-defined for every $t \ge 0$ and $\delta^T(C_0(x))$ holds the final halting configuration whenever $M(x)$ halts within $T$ steps. On input $x \in \{0, 1\}^n$, $M$ uses at most $S \ge n$ cells per tape and at most $T$ steps ($S \le T \le 2^{O(S)}$), computing a function $f(x)$ (left-adjusted on a designated tape upon halting, with $|f(x)| \le S$).

A $k$-tape Turing machine $R$ is **reversible** (an RTM, in BTV01 §2's $(2k+2)$-tuple quadruple format) if its transition rules have pairwise disjoint domains (forward deterministic) and pairwise disjoint ranges (backward deterministic), equivalently every node in its global configuration graph has in-degree $\le 1$ and out-degree $\le 1$. A **clean reversible simulation** of $M$ is an RTM $R$ that, starting with input $x$ on its input tape and all work/output tapes blank, halts with $x$ preserved on the input tape, $f(x)$ written on the output tape, and **all work tapes restored to completely blank**.

Following Bennett (1989) and BTV01 (§2–§3), any structured reversible imperative program built from (i) bijective register/tape updates (bitwise XOR, in-place nonzero linear bijections, reversible increment/decrement, swaps), (ii) reversible conditionals `if (cond) ... fi (cond)` whose guard is invariant across the body (or paired enter/exit guards), (iii) fixed-bound reversible loops, and (iv) reversible subroutine call/uncall via a dedicated call-stack tape compiles directly into a constant-tape quadruple-format RTM with $O(1)$ space overhead and at most $O(S_{\mathrm{total}})$ per-operation head-movement overhead (and into a 1-tape RTM with $O(1)$ space factor and $O(S')$ slowdown per step).

### 1.2 Main Theorems

**Theorem 1 (Improved General Multitape Reversible Time–Space Tradeoff).**
*Let $M$ be any halting deterministic $p$-tape Turing machine ($p \ge 1$ fixed) computing a function $f : \{0, 1\}^n \to \{0, 1\}^*$ in time $T$ and space $S$ ($n \le S \le T \le 2^{O(S)}$, with $T, S$ given or constructible). Then:*

1. *(Binary pebbling parameterization, directly improving BTV01 Theorem 1 & Corollary 1.)* *For every integer $k$ with $0 \le k \le \lceil \log_2 T \rceil$, setting $m := \lceil T / 2^k \rceil$, there is a clean reversible Turing machine simulating $M$ using:*
   $$S' = \begin{cases} O\!\left(n + |f(x)| + \min\!\big(\sqrt{T \log T},\, S\big)\right) & \text{if } k = 0, \\[4pt] S\big(1 + O(k)\big) & \text{if } k \ge 1, \end{cases}$$
   *(with work space $O(n + \min(\sqrt{T \log T}, S))$ at $k = 0$ if a write-only output tape—written in one left-to-right pass—is excluded from space; and $S' = (k + O(1))S$ tape cells for $k \ge 1$ under BTV01 §3.3's enlarged tape alphabet $\Sigma' = \Sigma^p \times \{0, 1\}^p$), and time*
   $$T' = \begin{cases} O\!\left((S + m) \cdot 3^k\right) & \text{if } k \ge 1 \text{ and } m \le (k + 1) S, \\[4pt] \mathrm{poly}(S, m) \cdot 3^k \cdot 2^{O\!\left(\min\!\left(\sqrt{m \log m},\; S\right)\right)} & \text{if } k = 0 \text{ or } m > (k + 1) S. \end{cases}$$
   *Eliminating $k$ for $S' \ge c S$: in BTV01's enlarged-alphabet tape-cell convention ($\Sigma' = \Sigma^p \times \{0, 1\}^p$, where $S' = (k + O(1))S$ cells and hence $k = S'/S - O(1)$), the reversible simulation time is literally*
   $$T' = \mathrm{poly}(S) \cdot 3^{S'/S} \cdot 2^{O\!\left(\min\!\left(\sqrt{\frac{T}{2^{S'/S}} \log \frac{T}{2^{S'/S}}},\; S\right)\right)}$$
   *(collapsing to $O(S' \cdot 3^{S'/S})$ once $T / 2^{S'/S} \le S'$); in fixed-alphabet bit space where $S' = c_0 (k + 1) S$ bits ($k = \Theta(S'/S)$), the same bound holds with $2^{S'/S}$ replaced by $2^{\Omega(S'/S)}$ (equivalently $2^{\Theta(S'/S)}$) and $3^{S'/S}$ by $3^{O(S'/S)}$. In both conventions, this strictly improves BTV01's linear exponent $O(T / 2^{S'/S})$ to its square root $O\!\left(\sqrt{(T/2^{S'/S}) \log(T/2^{S'/S})}\right)$.*

2. *(General $r$-ary pebbling parameterization, improving Williams 2000 Theorem 3.5.)* *For every constant $\varepsilon > 0$ and every segment count $L \in [1, T]$ with $m := \lceil T / L \rceil$, there is a clean reversible simulation using space $S' = O_\varepsilon(S (1 + \log L))$ (or $O(n + |f(x)| + \min(\sqrt{T \log T}, S))$ when $L = 1$, excluding $|f(x)|$ for a write-only output tape) and time*
   $$T' = \begin{cases} O_\varepsilon\!\left((S + m) \cdot L^{1+\varepsilon}\right) & \text{if } L \ge 2 \text{ and } m \le S \log L, \\[4pt] \mathrm{poly}(S, m) \cdot L^{1+\varepsilon} \cdot 2^{O\!\left(\min\!\left(\sqrt{m \log m},\; S\right)\right)} & \text{if } L = 1 \text{ or } m > S \log L. \end{cases}$$

3. *(Direct reversibility without LMT.)* *Whenever $m \le S^2 / \log S$, the simulation in (1)–(2) is directly reversible via explicit catalytic Cook–Mertz tree evaluation over $\mathbb{F}_{2^{2 \cdot 3^a}}$ (Lemma 4), without invoking Lange–McKenzie–Tapp (2000).*

**Corollary 1 (Breaking the Williams 2000 Theorem 4.1 Barrier — Strict Simultaneous Dominance).**
*For every pair of constructible bounds $(T, S)$ satisfying $S \cdot \omega(\log S) \le T \le S^2 \cdot 2^{o(\log S)}$ (for instance, $T = S^2$ or $T = S^2 \cdot 2^{\lfloor\sqrt{\log_2 S}\rfloor}$), there is a clean reversible simulation achieving simultaneously*
$$S' = o\!\left(S \log(T/S)\right) \qquad\text{and}\qquad T' = 2^{o(S)}.$$
*Specifically:*
- *At $T = S^2$ with $k = \lfloor \sqrt{\log_2 S} \rfloor$: $S' = O(S \sqrt{\log S}) = o(S \log S)$ and $T' = 2^{O\!\left(S \sqrt{\log S} / 2^{\frac{1}{2}\sqrt{\log S}}\right)} = 2^{o(S)}$.*
- *At $T = S^2 \cdot 2^{\lfloor \sqrt{\log_2 S} \rfloor}$ with $k = 2 \lfloor \sqrt{\log_2 S} \rfloor$: $S' = O(S \sqrt{\log S}) = o(S \log(T/S))$ and $T' = 2^{O\!\left(S \sqrt{\log S} / 2^{\frac{1}{2}\sqrt{\log S}}\right)} = 2^{o(S)}$.*
- *At $k = 0$ for $S \ll T \ll S^2 / \log S$ (e.g., $T = S^{3/2}$): $S' = O(n + |f(x)| + \sqrt{T \log T})$ (strictly $o(S)$ for decision problems or whenever $n + |f(x)| = o(S)$, or unconditionally in work space excluding a write-only output tape) and $T' = 2^{O(\sqrt{T \log T})} = 2^{o(S)}$, bypassing the black-box pebble-game / Frank–Ammer (1998) barrier for non-oracle Turing machines.*

*Comparison against all five prior reversible simulation benchmarks on $T = S^2 \cdot 2^{\sqrt{\log S}}$ (with $s := \sqrt{\log S}$):*

| Method | Reversible Space $S'$ | Reversible Time $T'$ | Relation to Theorem 1 |
| :--- | :--- | :--- | :--- |
| Bennett (1973) | $O(T) = O(S^2 2^s)$ | $O(T)$ | Polynomially ($S^{1+o(1)}$) larger space than $S \sqrt{\log S}$ |
| Bennett (1989) / Levine–Sherman (1990) | $\Omega(S \log(T/S)) = \Omega(S \log S)$ | $T^{1+\varepsilon}$ | Cannot run in space $o(S \log S)$ |
| Lange–McKenzie–Tapp (2000) | $O(S)$ | $2^{\Theta(S)}$ | Exponentially slower than $2^{o(S)}$ |
| BTV (2001) / Williams (2000) | $O(S \sqrt{\log S})$ | $2^{\Omega(S)}$ | Exponentially slower (Williams 2000 Thm 4.1) |
| Direct Williams (2025) + LMT (2000) | $O(\sqrt{T \log T}) = O(S 2^{s/2} \sqrt{\log S})$ | $2^{\Theta(S 2^{s/2} \sqrt{\log S})}$ | Strictly worse in **both** space ($\gg S \log S$) and time ($\gg 2^S$) |
| **Theorem 1 (this work)** | **$O(S \sqrt{\log S}) = o(S \log(T/S))$** | **$2^{O(S \sqrt{\log S} / 2^{s/2})} = 2^{o(S)}$** | **Strictly dominates all five simultaneously** |

**Theorem 2 (Single-Tape Refinement — Removing the $\sqrt{\log m}$ Factor).**
*Let $M$ be any halting deterministic **single-tape** Turing machine (the model of BTV01 §6) running in time $T$ and space $S$. Then for every $0 \le k \le \lceil \log_2 T \rceil$ with $m := \lceil T / 2^k \rceil$, there is a clean reversible Turing machine simulating $M$ using space $S' = S(1 + O(k))$ for $k \ge 1$ (or $O(n + |f(x)| + \min(\sqrt{T}, S))$ at $k = 0$, excluding $|f(x)|$ for a write-only output tape; and $(k + O(1))S$ cells under an enlarged alphabet) and time*
$$T' = \begin{cases} O\!\left((S + m) \cdot 3^k\right) & \text{if } k \ge 1 \text{ and } m \le (k + 1) S, \\[4pt] \mathrm{poly}(S, m) \cdot 3^k \cdot 2^{O\!\left(\min\!\left(\sqrt{m},\; S\right)\right)} & \text{if } k = 0 \text{ or } m > (k + 1) S. \end{cases}$$

**Corollary 2 (Linear-Space, $2^{\varepsilon S}$-Time Reversible Simulation at $T = S^2$ for Single-Tape TMs).**
*For every constant $\varepsilon > 0$, every single-tape deterministic Turing machine running in time $T = O(S^2)$ and space $S$ can be cleanly simulated by a reversible Turing machine in **linear space** $S' = O_\varepsilon(S)$ and time $T' = 2^{\varepsilon S}$ (partially answering Ryan Williams's 2000 §5 open question at $T = S^2$ for single-tape machines).*

---

## 2. Explicit Cyclotomic Binary Fields and Zero-Scratch Reversible Arithmetic

To build a completely explicit, uniform, search-free reversible algebraic engine over $\mathbb{F}_{2^w}$, we use the cyclotomic trinomials $P_a(X) := X^{2 \cdot 3^a} + X^{3^a} + 1$.

**Lemma 1 (Explicit Irreducible Fields $\mathbb{F}_{2^{2 \cdot 3^a}}$ and Reversible Arithmetic).**
*For every integer $a \ge 0$, let $h := 3^a$ and $w := 2 h = 2 \cdot 3^a$. Then:*
1. *$P_a(X) = X^{2h} + X^h + 1 \in \mathbb{F}_2[X]$ is irreducible over $\mathbb{F}_2$, so $\mathbb{F}_{2^w} := \mathbb{F}_2[X]/(P_a(X))$ is an explicit finite field of order $2^w$. Moreover, for any target integer $w_0 \ge 2$, the minimal $a \ge 0$ with $w = 2 \cdot 3^a \ge w_0$ satisfies $w_0 \le w < 3 w_0$.*
2. *Representing field elements as $w$-bit strings $(b_0, \dots, b_{w-1}) \in \{0, 1\}^w$:*
   - *Addition $(x, y) \mapsto (x, x + y) = (x, x \oplus y)$ is reversible in $O(w)$ time and $O(1)$ scratch space.*
   - *Out-of-place multiply-accumulate $(x, y, z) \mapsto (x, y, z \oplus x \cdot y)$ is reversible in $O(w^2)$ bit operations with **zero ancilla bits** as a reversible circuit and **$O(1)$ scratch space** on a multitape TM via synchronized head scans (or $O(\log w)$ bits with explicit binary loop counters).*
   - *Out-of-place inversion $(x, 0) \mapsto (x, x^{-1})$ for $x \in \mathbb{F}_{2^w}^*$ is reversible in $O(w^3)$ bit operations and $O(w^2)$ clean scratch space.*
   - *In-place nonzero scaling $y \mapsto \alpha \cdot y$ (given $\alpha \in \mathbb{F}_{2^w}^*$) is reversible in $O(w^3)$ bit operations and $O(w^2)$ clean scratch space.*

*Proof.*
**(1) Irreducibility of $P_a(X)$.**
Over $\mathbb{F}_2$ (where $-1 = 1$), $(X^h + 1)(X^{2h} + X^h + 1) = X^{3h} + 1 = X^{3^{a+1}} - 1$, so $P_a(X) = \Phi_{3^{a+1}}(X)$ is the $3^{a+1}$-th cyclotomic polynomial of degree $\varphi(3^{a+1}) = 2 \cdot 3^a = w$. Over $\mathbb{F}_2$, for any odd $N \ge 3$, $\Phi_N(X)$ splits into $\varphi(N) / \mathrm{ord}_N(2)$ distinct irreducible factors each of degree $\mathrm{ord}_N(2)$, where $\mathrm{ord}_N(2)$ is the multiplicative order of $2$ in $(\mathbb{Z}/N\mathbb{Z})^\times$. Thus $P_a$ is irreducible over $\mathbb{F}_2$ if and only if $\mathrm{ord}_{3^k}(2) = 2 \cdot 3^{k-1}$ for $k = a + 1$.

We prove by induction on $k \ge 1$ that $2^{2 \cdot 3^{k-1}} \equiv 1 + c_k \cdot 3^k \pmod{3^{k+1}}$ for an integer $c_k$ with $3 \nmid c_k$:
- *Base case ($k = 1$):* $2^2 = 4 = 1 + 1 \cdot 3^1$, so $c_1 = 1$, $3 \nmid c_1$.
- *Inductive step ($k \to k + 1$):* Write $2^{2 \cdot 3^{k-1}} = 1 + m_k \cdot 3^k$ with $m_k \equiv c_k \not\equiv 0 \pmod 3$. Cubing yields
  $$2^{2 \cdot 3^k} = (1 + m_k \cdot 3^k)^3 = 1 + m_k \cdot 3^{k+1} + m_k^2 \cdot 3^{2k+1} + m_k^3 \cdot 3^{3k}.$$
  Since $k \ge 1$, both $2k + 1 \ge k + 2$ and $3k \ge k + 2$, so $2^{2 \cdot 3^k} \equiv 1 + m_k \cdot 3^{k+1} \pmod{3^{k+2}}$ with $3 \nmid m_k$.

Now $\mathrm{ord}_{3^k}(2)$ divides $\varphi(3^k) = 2 \cdot 3^{k-1}$. Every proper divisor of $2 \cdot 3^{k-1}$ divides either $3^{k-1}$ or (when $k \ge 2$) $2 \cdot 3^{k-2}$. However, $2 \equiv -1 \pmod 3$ gives $2^{3^{k-1}} \equiv -1 \not\equiv 1 \pmod 3$, ruling out divisors of $3^{k-1}$; and for $k \ge 2$, the inductive congruence at $k - 1$ gives $2^{2 \cdot 3^{k-2}} \equiv 1 + c_{k-1} 3^{k-1} \not\equiv 1 \pmod{3^k}$ (as $3 \nmid c_{k-1}$), ruling out divisors of $2 \cdot 3^{k-2}$. Hence $\mathrm{ord}_{3^k}(2) = 2 \cdot 3^{k-1}$, proving irreducibility for all $a \ge 0$. Clearly $w_0 \le 2 \cdot 3^a < 3 w_0$ for minimal $a$ since the consecutive values scale by $3$.

**(2) Reversible arithmetic.**
- *Zero-scratch multiply-accumulate:* In $\mathbb{F}_{2^w} = \mathbb{F}_2[X]/(X^{2h} + X^h + 1)$, we have $X^{2h} = X^h + 1$ and hence $X^{3h} = X^h(X^h + 1) = X^{2h} + X^h = 1$. Therefore, for every $0 \le i, j < w = 2h$ with $k := i + j \in [0, 4h - 2]$:
  $$X^k \bmod P_a(X) = \begin{cases} X^k & \text{if } 0 \le k < 2h, \\ X^{k-h} + X^{k-2h} & \text{if } 2h \le k < 3h, \\ X^{k-3h} & \text{if } 3h \le k < 4h - 1, \end{cases}$$
  where every resulting exponent lies strictly in $[0, w - 1]$. Looping reversibly over $i, j \in \{0, \dots, w - 1\}$ and applying one (for $k < 2h$ or $k \ge 3h$) or two (for $2h \le k < 3h$) Toffoli gates controlled on $(x_i, y_j)$ targeting the corresponding bit(s) of $z$ computes $(x, y, z) \mapsto (x, y, z \oplus x \cdot y)$ in $O(w^2)$ bit operations with zero ancilla bits as a reversible circuit; on a multitape TM, tracking $i$, $j$, and the target offset(s) of $X^k \bmod P_a(X)$ via synchronized head sweeps across the $w$-bit registers (with $O(1)$ finite-state regime bits for $k < 2h$, $2h \le k < 3h$, and $k \ge 3h$) uses $O(1)$ scratch cells (or $O(\log w)$ bits if explicit binary loop counters are used).
- *Out-of-place inversion:* In $\mathbb{F}_{2^w}^*$, Lagrange's theorem gives $x^{-1} = x^{2^w - 2} = \prod_{k=1}^{w-1} x^{2^k}$. Allocate $2(w - 1)$ clean $w$-bit scratch registers $(s_1, \dots, s_{w-1})$ and $(p_1, \dots, p_{w-1})$ (total $O(w^2)$ bits). Compute $s_1 \leftarrow x \cdot x$, $s_{k+1} \leftarrow s_k \cdot s_k$, $p_1 \leftarrow s_1$, $p_{k+1} \leftarrow p_k \cdot s_{k+1}$ using out-of-place multiply-accumulate (note squaring $(s_k, 0) \mapsto (s_k, s_k^2)$ is $x_i \mapsto z_{2i \bmod P_a}$, using $O(w)$ CNOT gates). XOR $p_{w-1} = x^{-1}$ into the output register, then uncompute $p_{w-1}, \dots, p_1, s_{w-1}, \dots, s_1$ in reverse order back to $0$. Time: $O(w^3)$; scratch space: $O(w^2)$.
- *In-place scaling $y \mapsto \alpha y$:* Compute $\alpha^{-1}$ into a clean $w$-bit register (via out-of-place inversion), allocate a clean $w$-bit register $z = 0$, and execute three bijective steps: (i) $z \leftarrow z \oplus \alpha \cdot y$, giving $(y, \alpha y)$; (ii) $y \leftarrow y \oplus \alpha^{-1} \cdot z$, giving $(0, \alpha y)$; (iii) $\mathrm{Swap}(y, z)$, giving $(\alpha y, 0)$. Finally uncompute $\alpha^{-1}$ back to $0$. $\square$

---

## 3. Linearized Subspace Indicators and Affine-Subspace Lagrange Interpolation

Cook–Mertz tree evaluation needs (i) low-degree coordinate indicators $\chi_a(y)$ on a bit-packing subset $U \subset \mathbb{F}_{2^w}$ of size $2^u$, and (ii) univariate Lagrange interpolation weights $\lambda_\alpha$ on a set $A \subset \mathbb{F}_{2^w} \setminus \{0\}$ of size $2^v > D$. Choosing $U$ and $V$ as $\mathbb{F}_2$-linear subspaces and $A = X^v + V$ as an affine coset yields closed-form expressions computable in $O(w^3)$ reversible space (avoiding any $O(|U| w)$ or $O(|A| w)$ prefix-product space blowup!).

**Lemma 2 (Linearized Subspace Indicators and Affine-Subspace Lagrange Weights).**
*Fix $\mathbb{F}_{2^w}$ from Lemma 1. For any integer $1 \le \delta < w$, let $W_\delta := \mathrm{span}_{\mathbb{F}_2}\{1, X, \dots, X^{\delta - 1}\} \subset \mathbb{F}_{2^w}$ (the elements whose binary representation is supported on the low $\delta$ bits), and define the vanishing polynomial $L_\delta(y) := \prod_{a' \in W_\delta} (y + a')$ and constant $c_\delta := \prod_{0 \neq a' \in W_\delta} a' \in \mathbb{F}_{2^w}^*$. Then:*
1. *(Linearized recursion.)* *For every $y \in \mathbb{F}_{2^w}$, $L_\delta$ is an $\mathbb{F}_2$-linear map of the form $L_\delta(y) = \sum_{k=0}^\delta \gamma_k y^{2^k}$ with linear coefficient $\gamma_0 = c_\delta \neq 0$. Setting $L_0(y) = y$, $c_0 = 1$, and $b_{i, j} := L_i(X^j)$ ($0 \le i \le j < \delta$), we have for all $0 \le i < \delta$:*
   $$L_{i+1}(y) = L_i(y)^2 + b_{i, i} \cdot L_i(y), \qquad c_{i+1} = c_i \cdot b_{i, i}, \qquad b_{i+1, j} = b_{i, j}^2 + b_{i, i} \cdot b_{i, j} \;\; (j > i).$$
   *Hence $(L_\delta(y), c_\delta)$ can be computed cleanly and reversibly in $O(\delta^2 w) = O(w^3)$ scratch space and $O(\delta^2 w^2) = O(w^4)$ bit operations.*
2. *(Exact coordinate indicator $\chi_a$.)* *For $u \in [1, w - 1]$, $U := W_u$, and every $a \in U$, the degree-$(2^u - 1)$ polynomial $\chi_a(y) := \prod_{a' \in U \setminus \{a\}} \frac{y + a'}{a + a'}$ satisfies $\chi_a(a) = 1$, $\chi_a(a') = 0$ for $a' \in U \setminus \{a\}$, and*
   $$\chi_a(y) = \begin{cases} 1 & \text{if } y = a, \\ 0 & \text{if } y \in U \setminus \{a\}, \\ L_u(y) \cdot \big(c_u (y + a)\big)^{-1} & \text{if } y \notin U, \end{cases}$$
   *which is cleanly and reversibly computable in $O(w^3)$ scratch space and $O(w^4)$ bit operations.*
3. *(Affine-subspace Lagrange interpolation at $0$.)* *For $v \in [1, w - 1]$, let $V := W_v$, $\beta := X^v \in \mathbb{F}_{2^w} \setminus V$, and $A := \beta + V \subset \mathbb{F}_{2^w} \setminus \{0\}$ (so $|A| = 2^v$). For every polynomial $P(z) \in \mathbb{F}_{2^w}[z]$ of degree $\le 2^v - 1$,*
   $$P(0) = \sum_{\alpha \in \beta + V} \lambda_\alpha \, P(\alpha), \qquad \text{where}\qquad \lambda_\alpha := \frac{L_v(\beta)}{c_v \cdot \alpha} \in \mathbb{F}_{2^w}^*,$$
   *and each $\lambda_\alpha$ is cleanly and reversibly computable in $O(w^3)$ scratch space and $O(w^4)$ bit operations.*

*Proof.*
**(1)** Proceed by induction on $i = 0, \dots, \delta$. For $i = 0$, $W_0 = \{0\}$, $L_0(y) = y$, $c_0 = 1$, which is $\mathbb{F}_2$-linear with $\gamma_0 = 1 = c_0$. Assuming $L_i$ is $\mathbb{F}_2$-linear with kernel $W_i$, since $W_{i+1} = W_i \sqcup (X^i + W_i)$ and $X^i \notin W_i$ (hence $b_{i, i} = L_i(X^i) \neq 0$), we have in characteristic $2$:
$$L_{i+1}(y) = \prod_{a' \in W_i} (y + a') \prod_{a' \in W_i} (y + X^i + a') = L_i(y) \cdot L_i(y + X^i) = L_i(y)\big(L_i(y) + L_i(X^i)\big) = L_i(y)^2 + b_{i, i} L_i(y).$$
Because $z \mapsto z^2$ is $\mathbb{F}_2$-linear in characteristic $2$, $L_{i+1}$ is again $\mathbb{F}_2$-linear of the form $\sum_{k=0}^{i+1} \gamma'_k y^{2^k}$, with $\gamma'_0 = b_{i, i} \gamma_0 = b_{i, i} c_i$. Moreover,
$$c_{i+1} = \prod_{0 \neq a' \in W_i} a' \cdot \prod_{a' \in W_i} (X^i + a') = c_i \cdot L_i(X^i) = c_i \cdot b_{i, i}.$$
Storing the triangular table $\{b_{i, j} : 0 \le i \le j < \delta\}$ together with $(L_i(y), c_i)$ for $i = 0, \dots, \delta$ uses $O(\delta^2)$ registers of $w$ bits ($O(\delta^2 w)$ bits), computes each entry from level $i$ to $i+1$ via Lemma 1 out-of-place multiply-accumulate, copies $(L_\delta(y), c_\delta)$ to output, and uncomputes levels $\delta, \dots, 1$ in reverse.

**(2)** Since $U = W_u$ is an additive subgroup of $\mathbb{F}_{2^w}$, as $a'$ ranges over $U \setminus \{a\}$ the difference $a + a'$ ranges over $U \setminus \{0\}$, so $\prod_{a' \in U \setminus \{a\}} (a + a') = c_u$. Meanwhile $(y + a) \prod_{a' \in U \setminus \{a\}} (y + a') = L_u(y)$ in $\mathbb{F}_{2^w}[y]$. For $y \in U$, the values $\chi_a(a) = 1$ and $\chi_a(a') = 0$ ($a' \neq a$) hold by definition; for $y \notin U$, $y + a \neq 0$, so dividing yields $\chi_a(y) = L_u(y) (c_u (y + a))^{-1}$. Testing $y = a$ and $y \in U$ (checking whether the top $w - u$ bits of $y$ are $0$) is reversible, and Lemma 1 + Part (1) compute the $y \notin U$ branch cleanly in $O(w^3)$ space and $O(w^4)$ time.

**(3)** Since $\beta = X^v \notin V = W_v$, we have $0 \notin A = \beta + V$ and $L_v(\beta) \neq 0$. The vanishing polynomial of $A$ is
$$W_A(z) := \prod_{\alpha \in \beta + V} (z + \alpha) = \prod_{x \in V} \big((z + \beta) + x\big) = L_v(z + \beta) = L_v(z) + L_v(\beta)$$
by $\mathbb{F}_2$-linearity of $L_v$. Taking the formal derivative over $\mathbb{F}_{2^w}[z]$, every term $z^{2^k}$ ($k \ge 1$) has derivative $2^k z^{2^k - 1} = 0$ in characteristic $2$, leaving $W_A'(z) = L_v'(z) = c_v$ identically. Therefore, for each $\alpha \in A$, the unique Lagrange basis polynomial of degree $|A| - 1 = 2^v - 1$ for $\alpha$ is
$$\ell_\alpha(z) = \frac{\prod_{\alpha' \in A \setminus \{\alpha\}} (z + \alpha')}{\prod_{\alpha' \in A \setminus \{\alpha\}} (\alpha + \alpha')} = \frac{W_A(z)}{(z + \alpha) W_A'(\alpha)} = \frac{L_v(z) + L_v(\beta)}{c_v (z + \alpha)}.$$
Since $\deg(P) \le 2^v - 1$, $P(z) = \sum_{\alpha \in A} P(\alpha) \ell_\alpha(z)$. Evaluating at $z = 0$ (where $L_v(0) = 0$) gives $\ell_\alpha(0) = \frac{L_v(\beta)}{c_v \alpha} = \lambda_\alpha$. $\square$

---

## 4. Direct Reversible Catalytic Cook–Mertz Tree Evaluator (`R-CM`)

We now assemble an explicitly reversible Turing machine implementing Cook–Mertz's tree evaluation procedure (Cook–Mertz STOC 2024; Goldreich 2024/2025) over $\mathbb{F}_{2^w}$ with zero garbage and without LMT.

**Setup.** Let $R$ be a rooted tree of maximum height $h \ge 0$, maximum fan-in $d \ge 1$, and uniform node bit-length $\ell \ge 1$ (with $d \ell \ge 4$). Each node $v$ is identified by an index $\mathrm{id}(v)$ of at most $N_{\mathrm{id}}$ bits. We assume:
- *(Reversible navigation & node metadata.)* Given $\mathrm{id}(v)$, the arity $k_v \in \{0, \dots, d\}$, each child index $\mathrm{id}(v_c)$ ($c \in \{1, \dots, k_v\}$), and (for internal $v$) an auxiliary node description $\mathrm{meta}(v)$ of at most $S_{\mathrm{nav}}$ bits are **reversibly** computable (cleanly restoring all navigation scratch space) in space $S_{\mathrm{nav}}$ and time $T_{\mathrm{nav}}$. *(If only an irreversible navigator of space $S_{\mathrm{nav}}'$ and time $T_{\mathrm{nav}}'$ is given, Bennett (1973) makes it reversible with $S_{\mathrm{nav}} = O(S_{\mathrm{nav}}' + T_{\mathrm{nav}}')$ and $T_{\mathrm{nav}} = O(T_{\mathrm{nav}}')$.)*
- *(Reversible leaf evaluation.)* For every leaf $v$ ($k_v = 0$), the catalytic XOR update $(\mathrm{id}(v), R_{\mathrm{target}}) \mapsto (\mathrm{id}(v), R_{\mathrm{target}} \oplus \mathrm{pack}(\mathrm{val}(v)))$ (for $\mathrm{val}(v) \in \{0, 1\}^\ell$) is **reversibly** computable (cleanly restoring its work space) in space $S_{\mathrm{leaf}}$ and time $T_{\mathrm{leaf}}$. *(Any irreversible leaf evaluator of space $S_F$ and time $T_F$ yields $S_{\mathrm{leaf}} = O(S_F + T_F), T_{\mathrm{leaf}} = O(T_F)$ via Bennett 1973, whereas direct reversible leaf scans avoid the $O(T_{\mathrm{leaf}})$ history tape.)*
- *(Internal gate $F_v$.)* Each internal node $v$ ($k_v \in \{1, \dots, d\}$ children $v_1, \dots, v_{k_v}$) has a (possibly irreversible) deterministic TM computing $F_v(\mathrm{meta}(v), x_1, \dots, x_{k_v}) \in \{0, 1\}^\ell$ in time $T_F$ and space $S_F$, defining $\mathrm{val}(v) := F_v(\mathrm{meta}(v), \mathrm{val}(v_1), \dots, \mathrm{val}(v_{k_v}))$.

**Algebraic parameter selection.** Set:
$$u := \lceil \log_2(d \ell) \rceil, \qquad r := \left\lceil \frac{\ell}{u} \right\rceil, \qquad D := d \cdot r \cdot (2^u - 1), \qquad v := \lceil \log_2(D + 1) \rceil,$$
and let $a \ge 0$ be minimal such that $w := 2 \cdot 3^a \ge v + 1$. Define the packing map $\mathrm{pack} : \{0, 1\}^\ell \hookrightarrow W_u^r \subset \mathbb{F}_{2^w}^r$ splitting an $\ell$-bit string into $r$ chunks of $u$ bits (zero-padding the final chunk if $u \nmid \ell$). Note:
- Since $d \ell \ge 4$, we have $u \ge 2$, $2^u < 2 d \ell$, and $r = \lceil \ell / u \rceil \le \ell$, hence $D = d r (2^u - 1) < 2 d^2 \ell^2$, $D + 1 \le 2 d^2 \ell^2$, $v = \lceil \log_2(D + 1) \rceil \le 1 + \lceil 2 \log_2(d \ell) \rceil \le 2 u + 1$, and by Lemma 1(1), $w < 3(v + 1) \le 6 u + 6 \le 9 u$ (using $u \ge 2$).
- Moreover, $D \ge 2^u - 1 \implies v \ge u \implies w \ge v + 1 > u$, so both $U = W_u$ and $V = W_v$ are strict subspaces of $\mathbb{F}_{2^w}$ (so Lemma 2 applies).
- Using $d + 1 \le 2 d$ and $r < \frac{\ell}{u} + 1$, the total bit size of $(d + 1)$ register-vectors $R_0, R_1, \dots, R_d \in \mathbb{F}_{2^w}^r$ satisfies the universal bound
  $$(d + 1) \cdot r \cdot w < 2 d \left(\frac{\ell}{u} + 1\right) \cdot 9 u = 18 d (\ell + u) = 18 d \big(\ell + \lceil \log_2(d \ell) \rceil\big) = O\big(d (\ell + \log d)\big) \text{ bits},$$
  which is $O(d \ell)$ whenever $\ell = \Omega(\log d)$ (and in particular whenever $d = O(1)$ is constant, as in Lemma 4).

**Lemma 3 (Direct Reversible Catalytic Tree Evaluator `R-CM`).**
*Under the setup above, there is an explicit reversible Turing machine implementing the procedure `Eval(v, target)` on $(d + 1)$ register-vectors $R_0, \dots, R_d \in \mathbb{F}_{2^w}^r$ (plus clean internal stack and scratch tapes) such that:*
1. *(Catalytic correctness & clean reversibility.)* *For every node $v$ of $R$, every $\mathrm{target} \in \{0, \dots, d\}$, and every initial register state $(\tau_0, \dots, \tau_d) \in (\mathbb{F}_{2^w}^r)^{d+1}$ (with all internal stack and scratch tapes initially blank), `Eval(v, target)` halts with:*
   $$R_{\mathrm{target}} = \tau_{\mathrm{target}} \oplus \mathrm{pack}(\mathrm{val}(v)), \qquad R_i = \tau_i \;\; (\forall i \neq \mathrm{target}),$$
   *and all internal stack and scratch tapes restored to completely blank. Every elementary transition is locally invertible; executing the exact reversed program `Eval^{-1}(v, target)` restores the entire machine state.*
2. *(Space and time complexity.)* *The total work space of `Eval(root, target)` is*
   $$S_{\mathrm{R\text{-}CM}} = O\!\Big(d (\ell + \log d) + S_F + T_F + S_{\mathrm{nav}} + S_{\mathrm{leaf}} + h \cdot \big(N_{\mathrm{id}} + \log(d \ell)\big)\Big) \text{ bits},$$
   *and its running time is*
   $$T_{\mathrm{R\text{-}CM}} \le (2 d \cdot 2^v)^h \cdot 2^{d \ell} \cdot \mathrm{poly}\!\big(d, \ell, T_F, T_{\mathrm{nav}}, T_{\mathrm{leaf}}, S_{\mathrm{R\text{-}CM}}\big) = 2^{O(h \log(d \ell) + d \ell)} \cdot \mathrm{poly}\!\big(T_F, T_{\mathrm{nav}}, T_{\mathrm{leaf}}, S_{\mathrm{R\text{-}CM}}\big).$$

*Proof.*
**Algorithm `Eval(v, target)`:** First reversibly compute the arity $k_v \in \{0, \dots, d\}$ from $\mathrm{id}(v)$ into a clean $\lceil \log_2(d + 1) \rceil$-bit register (space $S_{\mathrm{nav}}$, time $T_{\mathrm{nav}}$), branch reversibly on `k_v == 0`, and uncompute $k_v$ cleanly at the end of the call:
- *Base case ($v$ is a leaf, $k_v = 0$):* Invoke the reversible leaf evaluator on $(\mathrm{id}(v), R_{\mathrm{target}})$ to compute $R_{\mathrm{target}} \leftarrow R_{\mathrm{target}} \oplus \mathrm{pack}(\mathrm{val}(v))$ directly while restoring all leaf scratch to blank (space $S_{\mathrm{leaf}}$, time $T_{\mathrm{leaf}}$; zero history tape whenever the leaf evaluator is directly reversible).
- *Recursive case ($v$ is internal with $k_v \in \{1, \dots, d\}$ children $v_1, \dots, v_{k_v}$):* Let $s_1 < s_2 < \dots < s_{k_v}$ be the first $k_v$ indices in $\{0, \dots, d\} \setminus \{\mathrm{target}\}$. Loop reversibly over $j = 0, 1, \dots, 2^v - 1$, setting $\alpha := X^v \oplus j \in \beta + V$ (so $\alpha \neq 0$):
  1. *(Catalytic shift & child evaluation.)* For $c = 1, \dots, k_v$:
     - Apply Lemma 1 in-place scaling $R_{s_c} \leftarrow \alpha \cdot R_{s_c}$ coordinatewise across all $r$ coordinates.
     - Reversibly compute child index $\mathrm{id}(v_c)$ into a clean $N_{\mathrm{id}}$-bit register (space $S_{\mathrm{nav}}$, time $T_{\mathrm{nav}}$), push stack frame $(\mathrm{id}(v), \mathrm{target}, k_v, c, \mathrm{FWD}, j)$, swap $\mathrm{id}(v_c)$ into the current-node register (leaving all shared navigation scratch blank), and recursively call `Eval(v_c, s_c)`; upon return, pop the stack frame, swap $\mathrm{id}(v_c)$ back out, and run the inverse reversible navigator to uncompute $\mathrm{id}(v_c) \to 0$.
  2. *(Reversible low-degree extension accumulation.)* Reversibly pre-fetch $\mathrm{meta}(v)$ from $\mathrm{id}(v)$ into shared single-frame scratch (space $S_{\mathrm{nav}}$, time $T_{\mathrm{nav}}$) and compute the Lagrange weight $\lambda_\alpha = \frac{L_v(\beta)}{c_v \alpha} \in \mathbb{F}_{2^w}^*$ into a clean $w$-bit register via Lemma 2(3). Loop reversibly over all $x = (x_1, \dots, x_{k_v}) \in (\{0, 1\}^\ell)^{k_v}$ using a clean $k_v \ell$-bit binary counter:
     - Compute $y = F_v(\mathrm{meta}(v), x) \in \{0, 1\}^\ell$ into a clean $\ell$-bit register via Bennett's (1973) history-tape simulation (space $O(S_F + T_F)$, time $O(T_F)$).
     - Allocate a clean prefix-product array $P_0, P_1, \dots, P_{k_v r} \in \mathbb{F}_{2^w}$ (size $(k_v r + 1) w = O(d(\ell + \log d))$ bits), initialized by flipping $P_0 : 0 \to 1$. For each $(c, t) \in [k_v] \times [r]$ (linear index $q = (c - 1) r + t$): compute $\chi_{\mathrm{pack}(x_c)_t}((R_{s_c})_t)$ into a clean $w$-bit register via Lemma 2(2) (space $O(w^3)$), compute $P_q \leftarrow P_{q-1} \cdot \chi$ via Lemma 1 out-of-place multiply-accumulate, and uncompute $\chi$.
     - Compute $\mu \leftarrow \lambda_\alpha \cdot P_{k_v r}$ into a clean $w$-bit register. For each $t = 1, \dots, r$, accumulate $(R_{\mathrm{target}})_t \leftarrow (R_{\mathrm{target}})_t \oplus \mu \cdot \mathrm{pack}(y)_t$ via Lemma 1 zero-scratch multiply-accumulate. Uncompute $\mu$.
     - Run the prefix-product loop in reverse to uncompute $P_{k_v r}, \dots, P_1$ back to $0$, and reset $P_0 : 1 \to 0$.
     - Run Bennett's (1973) inverse to uncompute $y$ and the history tape back to $0$.
     Uncompute $\lambda_\alpha$ and $\mathrm{meta}(v)$ back to $0$.
  3. *(Exact catalytic restoration.)* For $c = k_v, k_v - 1, \dots, 1$:
     - Reversibly compute $\mathrm{id}(v_c)$, push stack frame $(\mathrm{id}(v), \mathrm{target}, k_v, c, \mathrm{BWD}, j)$, swap $\mathrm{id}(v_c)$ into the current-node register, and recursively call `Eval^{-1}(v_c, s_c)`; upon return, pop the stack frame and run the inverse reversible navigator to uncompute $\mathrm{id}(v_c) \to 0$.
     - Apply Lemma 1 in-place scaling $R_{s_c} \leftarrow \alpha^{-1} \cdot R_{s_c}$ coordinatewise across all $r$ coordinates.

**Proof of catalytic correctness (strong induction on height $h(v)$).**
For $h(v) = 0$ (leaf), the base case XORs $\mathrm{pack}(\mathrm{val}(v))$ into $R_{\mathrm{target}}$ and touches no other register. For $h(v) \ge 1$, assume the claim holds for all children $v_1, \dots, v_{k_v}$ (which have height $< h(v)$). Fix initial contents $(\tau_0, \dots, \tau_d)$ and any iteration $j$ with $\alpha = X^v + j \in \beta + V$.
- By the induction hypothesis, each call `Eval(v_c, s_c)` in Step 1 modifies *only* $R_{s_c}$ (leaving $R_{\mathrm{target}}$ and all $R_{s_{c'}}$ with $c' \neq c$ untouched!). Hence after Step 1, $R_{s_c} = \alpha \tau_{s_c} + \mathrm{pack}(\mathrm{val}(v_c)) =: L_c(\alpha)$ for every $c \in [k_v]$, while all other registers retain their pre-iteration values.
- In Step 2, the registers $R_{s_1}, \dots, R_{s_{k_v}}$ are read-only, and for every $x \in (\{0, 1\}^\ell)^{k_v}$ the prefix product equals $P_{k_v r} = \prod_{c=1}^{k_v} \prod_{t=1}^r \chi_{\mathrm{pack}(x_c)_t}(L_c(\alpha)_t)$. Thus Step 2 XORs $\lambda_\alpha \cdot \widetilde{F}_v(L_1(\alpha), \dots, L_{k_v}(\alpha))$ into $R_{\mathrm{target}}$, where
  $$\widetilde{F}_v(y_1, \dots, y_{k_v}) := \sum_{x \in (\{0, 1\}^\ell)^{k_v}} \mathrm{pack}(F_v(x)) \prod_{c=1}^{k_v} \prod_{t=1}^r \chi_{\mathrm{pack}(x_c)_t}(y_{c, t}) \in \mathbb{F}_{2^w}[y_{1, 1}, \dots, y_{k_v, r}]^r.$$
- In Step 3, by the induction hypothesis (and since `Eval^{-1}` is the exact inverse of `Eval`, which in characteristic $2$ XORs $\mathrm{pack}(\mathrm{val}(v_c))$ a second time), each $R_{s_c}$ is restored from $\alpha \tau_{s_c} + \mathrm{pack}(\mathrm{val}(v_c))$ to $\alpha \tau_{s_c}$, and then scaled by $\alpha^{-1}$ back to $\tau_{s_c}$.
- Because each $\chi_a$ has degree $2^u - 1$, each coordinate of $\widetilde{F}_v$ has total degree at most $k_v r (2^u - 1) \le d r (2^u - 1) = D$. Since each $L_c(\alpha) = \alpha \tau_{s_c} + \mathrm{pack}(\mathrm{val}(v_c))$ is affine-linear in $\alpha$, each coordinate of the univariate polynomial $Q(\alpha) := \widetilde{F}_v(L_1(\alpha), \dots, L_{k_v}(\alpha))$ has degree $\le D \le 2^v - 1$. Summing Step 2 over all $\alpha \in \beta + V$ and invoking Lemma 2(3), the total net change to $R_{\mathrm{target}}$ is
  $$\sum_{\alpha \in \beta + V} \lambda_\alpha Q(\alpha) = Q(0) = \widetilde{F}_v\big(\mathrm{pack}(\mathrm{val}(v_1)), \dots, \mathrm{pack}(\mathrm{val}(v_{k_v}))\big).$$
  Because $\mathrm{pack}$ maps $(\{0, 1\}^\ell)^{k_v}$ injectively into $W_u^{k_v r}$ and $\chi_a(a') = \mathbf{1}_{a = a'}$ for all $a, a' \in W_u$ (Lemma 2(2)), the indicator product in $\widetilde{F}_v$ equals $1$ at the unique term $x = (\mathrm{val}(v_1), \dots, \mathrm{val}(v_{k_v}))$ and $0$ at all other terms. Therefore $Q(0) = \mathrm{pack}(F_v(\mathrm{val}(v_1), \dots, \mathrm{val}(v_{k_v}))) = \mathrm{pack}(\mathrm{val}(v))$. Every other register $R_i$ ($i \neq \mathrm{target}$) was restored to $\tau_i$ at the end of every iteration, and all scratch tapes are blank.

**Reversibility, space, and time.** Every sub-operation is a bijective register update, fixed-bound loop, or reversible call/uncall with clean stack push/pop, so the entire procedure is a reversible Turing machine.
- *Space:* Register-vectors $(d + 1) r w = O(d(\ell + \log d))$ bits; call stack of depth $\le h$ with frames of $N_{\mathrm{id}} + 3\lceil \log_2(d+1) \rceil + 1 + v = O(N_{\mathrm{id}} + \log(d\ell))$ bits; shared single-frame scratch (always blank before every recursive call and reused across all levels) consisting of the $k_v \ell$-bit counter $x$, Bennett 1973 history/work tape $O(S_F + T_F)$ for internal $F_v$ only, prefix-product array $(d r + 1) w = O(d(\ell + \log d))$ bits, navigation/metadata scratch $O(S_{\mathrm{nav}})$, leaf scratch $O(S_{\mathrm{leaf}})$, and field scratch $O(w^3) = O(\log^3(d\ell)) = O(d \ell)$ bits. Summing gives $S_{\mathrm{R\text{-}CM}}$.
- *Time:* Let $M := 2^v \le 2(D + 1) = O((d \ell)^2)$. The running time satisfies $T(0) \le \mathrm{poly}(d, \ell, T_{\mathrm{nav}}, T_{\mathrm{leaf}}, S_{\mathrm{R\text{-}CM}})$ and $T(h) \le M \cdot \big(2 d \cdot T(h - 1) + (2 d \cdot T_{\mathrm{nav}} + 2^{d \ell} \cdot \mathrm{poly}(d, \ell, T_F)) \cdot \mathrm{poly}(S_{\mathrm{R\text{-}CM}})\big)$, which solves to $(2 d M)^h \cdot 2^{d \ell} \cdot \mathrm{poly}(d, \ell, T_F, T_{\mathrm{nav}}, T_{\mathrm{leaf}}, S_{\mathrm{R\text{-}CM}}) = 2^{O(h \log(d\ell) + d\ell)} \cdot \mathrm{poly}(T_F, T_{\mathrm{nav}}, T_{\mathrm{leaf}}, S_{\mathrm{R\text{-}CM}})$. $\square$

---

## 5. The 3-Window Block Computation Graph and Direct Reversible Bridge (`bridge_CM`)

To plug Lemma 3 into Bennett's reversible pebble game, we must implement the reversible involution
$$\mathrm{bridge}(s, t, m) : \quad (C_s, C_t) \longmapsto \big(C_s,\, C_t \oplus \delta^m(C_s)\big)$$
starting from an **arbitrary** read-only intermediate configuration $C_s$ of $M$ (of space $S$, where heads may sit anywhere in $\{0, \dots, S - 1\}$), without modifying $M$ to be block-respecting and without leaking any garbage.

### 5.1 Construction of the 3-Window Block Graph $G'$

Fix a $p$-tape TM $M$, space bound $S$, starting configuration $C_s$ with head positions $P_h := \mathrm{pos}_h(C_s) \in \{0, \dots, S - 1\}$ ($h \in [p]$), step count $m \ge 1$, and block size $b \in [1, m]$. Let $B := \lceil m / b \rceil$ be the number of time blocks, where time block $i \in \{1, \dots, B\}$ simulates $s_i := \min(b,\, m - (i - 1) b)$ steps of $M$.

For each tape $h \in [p]$ and block index $\rho \in [-B, +B]$, define the contiguous tape block $\mathrm{Blk}(h, \rho)$ to be the $b$ positions $\{P_h + \rho b + \xi : 0 \le \xi < b\} \subset \mathbb{Z}$. Because the map $(\rho, \xi) \mapsto P_h + \rho b + \xi$ is injective on $\mathbb{Z} \times \{0, \dots, b - 1\}$, distinct blocks $\mathrm{Blk}(h, \rho)$ are **strictly pairwise disjoint** subsets of $\mathbb{Z}$ (even when $S < 2 m$). Any position outside $[0, S - 1]$ is treated as holding a fixed out-of-bounds sentinel symbol $\bot \notin \Sigma$.

During time block $i$ ($s_i \le b$ steps), if head $h$ starts inside block $r(h, i)$ at offset $\mathrm{off}_h \in \{0, \dots, b - 1\}$, it moves at most $b$ cells left or right, so it can only visit cells within the **3-window**
$$W(h, i) := \{r(h, i) - 1,\; r(h, i),\; r(h, i) + 1\},$$
and ends in block $r(h, i) + \Delta_h$ for a block shift $\Delta_h \in \{-1, 0, +1\}$.

A **candidate shift sequence** is a tuple $G' = \{m_{(h, i)} \in \{-1, 0, +1\} : h \in [p],\, 1 \le i \le B - 1\}$ (there are exactly $3^{p(B - 1)}$ candidates, encoded in $O(p B)$ bits). Given $G'$, define for $i \in \{1, \dots, B\}$:
$$r(h, 1) := 0, \qquad r(h, i) := \sum_{t=1}^{i-1} m_{(h, t)} \quad (i \ge 2).$$
Note $|r(h, i)| \le i - 1 < B$, so $W(h, i) \subseteq [-B, +B]$. For each $i \in \{1, \dots, B\}$, each $h \in [p]$, and each $\delta \in \{-1, 0, +1\}$, let $\rho := r(h, i) + \delta$ and define the **last provider**
$$\mathrm{prev}(h, i, \rho) := \max\big(\{0\} \cup \{j \in \{1, \dots, i - 1\} : \rho \in W(h, j)\}\big).$$
The **3-window DAG** associated with $G'$ has internal nodes $\{1, \dots, B\}$ and source nodes $\{(\mathrm{SRC}, h, \rho) : h \in [p],\, \rho \in [-B, +B]\}$. The predecessor list of node $i$ consists of node $i - 1$ (if $i > 1$) together with, for each $(h, \delta) \in [p] \times \{-1, 0, +1\}$, node $j = \mathrm{prev}(h, i, r(h, i) + \delta)$ if $j > 0$, or source leaf $(\mathrm{SRC}, h, r(h, i) + \delta)$ if $j = 0$ (deduplicating identical node predecessors if desired; in either case, the in-degree is at most $d := 3p + 1 = O(1)$). Unrolling the DAG from any target node $i^* \in \{1, \dots, B\}$ produces a tree $R_{G'}(i^*)$ of height at most $i^* \le B$ and fan-in at most $d = 3p + 1$, where each node's index $\mathrm{id}(v)$ is its DAG node label (requiring $N_{\mathrm{id}} = O(\log B) = O(\log m)$ bits).

**Zero-history reversible computation of $\mathrm{prev}(h, i, \rho)$ and navigation.** Given $G'$, $i \in \{1, \dots, B\}$, $h \in [p]$, and $\rho = r(h, i) + \delta$, we compute $(\mathrm{best}, \mathrm{off}_{\mathrm{prev}}) = (\mathrm{prev}(h, i, \rho),\, \rho - r(h, \mathrm{prev}))$ into clean $O(\log B)$-bit and $2$-bit registers with **zero history tape** via a reversible backward scan:
1. Scan $t = 1, \dots, i - 1$ forward along $G'$, reversibly accumulating $r_{\mathrm{cur}} \leftarrow r_{\mathrm{cur}} + m_{(h, t)}$ (starting from $r_{\mathrm{cur}} = 0$, ending at $r_{\mathrm{cur}} = r(h, i)$). Set $\rho := r_{\mathrm{cur}} + \delta$.
2. Loop reversibly backward over $j = i - 1, i - 2, \dots, 1$:
   - Reversibly update $r_{\mathrm{cur}} \leftarrow r_{\mathrm{cur}} - m_{(h, j)}$ (so $r_{\mathrm{cur}} = r(h, j)$).
   - Execute the strictly reversible paired-guard conditional
     $$\texttt{if (best == 0 and } |\rho - r_{\mathrm{cur}}| \le 1\texttt{) } \texttt{best \^{}= j; off\_prev \^{}= } (\rho - r_{\mathrm{cur}}) \texttt{ fi (best == j)}.$$
Because $j$ descends strictly, any earlier match satisfies $\mathrm{best} > j$, so the exit guard `best == j` holds if and only if the body fired on iteration $j$; moreover, at the end of $j = 1$, $r_{\mathrm{cur}}$ returns automatically to $r(h, 1) = 0$. Running the exact reverse uncomputes $(\mathrm{best}, \mathrm{off}_{\mathrm{prev}})$ cleanly. Thus child navigation and arity checks run reversibly in space $S_{\mathrm{nav}} = O(\log B) = O(\log m)$ bits and time $T_{\mathrm{nav}} = O(B)$ (with amortized MSB-tracked counters, or $O(B \log B) \le O(B \log m)$ with direct comparisons), with zero history tape.

### 5.2 Node Encodings, Consistency-Checking Functions $F_i$, and Uniqueness

Every node of $R_{G'}$ outputs an $\ell$-bit string with
$$\ell := 1 + \lceil \log_2 |Q| \rceil + p\big(\lceil \log_2 b \rceil + 2\big) + 3 p b \lceil \log_2(|\Sigma| + 1) \rceil = O(b)$$
(taking $\ell \ge 4$). Bit $0$ is the status bit (`1 = OK`, `0 = FAIL`), with the all-zero string $0^\ell$ representing `FAIL`.
- **Source leaf $(\mathrm{SRC}, h, \rho)$ (direct reversible zero-history scan):** outputs `(OK, block_symbols)` padded to $\ell$ bits, where `block_symbols` consists of the $b$ cells of $C_s$ at positions $P_h + \rho b + \xi$ ($\xi \in [0, b - 1]$), substituting $\bot$ for positions outside $[0, S - 1]$. Rather than running Bennett (1973) on a leaf scan (which would leak $O(S)$ history-tape bits), we XOR $\mathrm{pack}(\mathrm{val}(\mathrm{SRC}, h, \rho))$ directly into $R_{\mathrm{target}}$ reversibly with **zero history tape**:
  1. Compute $z_{\min} := P_h + \rho b$, $z_{\mathrm{lo}} := \max(0, z_{\min})$, and $z_{\mathrm{hi}} := \min(S, z_{\min} + b)$ into clean $O(\log S + \log m)$-bit scratch registers, and XOR bit `1` (`OK`) into bit $0$ of $(R_{\mathrm{target}})_0$.
  2. If $z_{\mathrm{lo}} < z_{\mathrm{hi}}$, seek tape $h$ of read-only $C_s$ rightward by $z_{\mathrm{lo}}$ cells using a reversible MSB-tracked decrementing binary counter ($O(z_{\mathrm{lo}}) = O(S)$ amortized bit operations), then advance across the $z_{\mathrm{hi}} - z_{\mathrm{lo}} \le b$ in-bounds cells while sweeping linearly along $R_{\mathrm{target}}$ (length $r w = O(b)$ bits) to XOR each $\lceil \log_2(|\Sigma| + 1) \rceil$-bit symbol directly into its packed bit positions ($O(b)$ time), and seek $C_s$'s head back to $0$ reversing the counter.
  3. For the at most two out-of-bounds ranges $\xi \in [0, \min(b, z_{\mathrm{lo}} - z_{\min}))$ and $\xi \in [\max(0, z_{\mathrm{hi}} - z_{\min}), b)$, linearly XOR the constant $\bot$ into the corresponding packed bit positions of $R_{\mathrm{target}}$ ($O(b)$ time), and uncompute $z_{\min}, z_{\mathrm{lo}}, z_{\mathrm{hi}}$ back to $0$.
  This uses $S_{\mathrm{leaf}} = O(\log S + \log m)$ space and $T_{\mathrm{leaf}} = O(S + b)$ time with zero history tape. At $k = 0$ (starting directly from input $x \in \{0, 1\}^n$ with $P_h = 0$ and blank work tapes, where $S \le T = m$ and $|z_{\min} + \xi| \le (B + 1) b < 2m$), tape $h = 1$ scans read-only $x$ on $[0, n)$ and linearly fills $\sqcup$ on $[n, S)$ and $\bot$ outside $[0, S)$ (tapes $h \ge 2$ fill $\sqcup$ on $[0, S)$ and $\bot$ outside $[0, S)$), taking $S_{\mathrm{leaf}} = O(\log n + \log m)$ space and $T_{\mathrm{leaf}} = O(n + b)$ time with zero history tape.
- **Internal node $i \in \{1, \dots, B\}$:** encodes either `FAIL` ($0^\ell$) or
  $$\mathrm{content}(i) = \Big(\mathrm{OK},\; q^{(i)},\; (\mathrm{off}_h^{(i)})_{h=1}^p,\; (\tilde{\Delta}_h^{(i)})_{h=1}^p,\; \big(B_{h, -1}^{(i)}, B_{h, 0}^{(i)}, B_{h, +1}^{(i)}\big)_{h=1}^p\Big),$$
  where $\tilde{\Delta}_h^{(i)} \in \{-1, 0, +1\}$ records the actual shift at the end of time block $B$ (and is $0$ for $i < B$). Before Step 2 of `Eval` (and uncomputed immediately after Step 2), the reversible navigator pre-fetches node $i$'s local metadata
  $$\mathrm{meta}(i) := \Big(\mathbf{1}[i = 1],\; \mathbf{1}[i = B],\; q_0,\; s_i,\; (m_{(h, i)})_{h=1}^p,\; \big(\mathbf{1}[\mathrm{prev}(h, i, r(h, i) + \delta) > 0],\; \rho - r(h, \mathrm{prev})\big)_{h \in [p],\, \delta \in \{-1, 0, +1\}}\Big)$$
  —consisting of $O(1)$ bits of flags, start state $q_0$ (read at offset $0$ of $C_s$), target shifts $m_{(h,i)}$, and provider sub-block offsets $\rho - r(h, \mathrm{prev}) \in \{-1, 0, +1\}$, plus the $O(\log b)$-bit step count $s_i = \min(b, m - (i - 1)b)$—using the zero-history reversible backward scan above in $O(\log m)$ space and $O(B)$ time (already absorbed into $S_{\mathrm{nav}} = O(\log m)$ and $T_{\mathrm{nav}} = O(B)$). Given $\mathrm{meta}(i)$ and the child inputs, the local function $F_i$ performs:
  1. *Error propagation:* If any predecessor input has status bit $\neq \mathrm{OK}$ or an out-of-range field, output `FAIL`.
  2. *Window assembly:* Obtain initial state $q$ and offsets $(\mathrm{off}_h)$ from $q_0$ in $\mathrm{meta}(i)$ (if $i = 1$, where $\mathrm{off}_h = 0$) or from predecessor $i - 1$ (if $i > 1$). For each $(h, \delta) \in [p] \times \{-1, 0, +1\}$, using the pre-fetched provider flag and relative offset $\delta' = \rho - r(h, \mathrm{prev}) \in \{-1, 0, +1\}$ in $\mathrm{meta}(i)$, extract the $b$-symbol block from the corresponding source-leaf input (if $\mathrm{prev} = 0$) or extract sub-block $B_{h, \delta'}^{(j)}$ from the corresponding internal predecessor input (if $\mathrm{prev} > 0$). Place these $3b$ symbols on local tape $h$ with head at local coordinate $y_h := b + \mathrm{off}_h \in [b, 2b - 1]$.
  3. *Local simulation:* Simulate $M$ for $s_i \le b$ steps on the $p$ local $3b$-cell tapes (using e.g. a unary $s_i$-cell step counter; note $y_h$ always remains in $[0, 3b - 1]$). If any head reads $\bot$, output `FAIL`.
  4. *Shift verification:* Let $y_h' \in [0, 3b - 1]$ be head $h$'s final local coordinate, $\Delta_h := \lfloor y_h' / b \rfloor - 1 \in \{-1, 0, +1\}$, and $\mathrm{off}_h' := y_h' \bmod b$. **If $i < B$ and $\Delta_h \neq m_{(h, i)}$ for any $h \in [p]$, output `FAIL`.**
  5. *Output:* Return $(\mathrm{OK}, q', (\mathrm{off}_h'), (\Delta_h \text{ if } i = B \text{ else } 0), (B'_{h, -1}, B'_{h, 0}, B'_{h, +1}))$.

Because $\mathrm{meta}(i)$ is pre-fetched reversibly outside $F_i$ (taking $O(B)$ time and $O(\log m)$ space, absorbed into $T_{\mathrm{nav}}, S_{\mathrm{nav}}$ and $O(B \log m)$), $F_i$ performs no scan of $G'$ or $C_s$ and is computable on a multitape TM in deterministic time $T_F = O(b)$ and space $S_F = O(b)$.

**Claim 1 (Soundness and Uniqueness of the 3-Window Graph).**
*Let $G^*$ be the true block-shift sequence of $M$ running for $m$ steps from valid configuration $C_s$.*
1. *For $G' = G^*$, every node $i \in \{1, \dots, B\}$ of $R_{G^*}(i)$ evaluates to $\mathrm{val}(i) \neq \mathrm{FAIL}$, containing the exact control state, head offsets, and 3-window tape contents of $M$ after $\min(i b, m)$ steps.*
2. *For every $G' \neq G^*$, the root of $R_{G'}(B)$ evaluates to $\mathrm{val}(B) = \mathrm{FAIL}$.*

*Proof.*
(1) Straightforward induction on $i = 1, \dots, B$: since $C_s$ is valid and $M$ stays inside $[0, S - 1]$, no head reads $\bot$; by definition of $\mathrm{prev}(h, i, \rho)$, each tape block $\rho \in W(h, i)$ is fetched from the exact last time block that could have modified it (or from $C_s$ if never previously visited); and since $G' = G^*$, Step 4 always passes.
(2) Suppose $G' \neq G^*$ and let $i_0 \in \{1, \dots, B - 1\}$ be the *minimum* index such that $m_{(h, i_0)} \neq m^*_{(h, i_0)}$ for some $h \in [p]$. For every $i < i_0$, the induced subgraph on $\{1, \dots, i\}$ depends only on shifts $t < i \le i_0 - 1$, where $G'$ and $G^*$ agree identically. Hence by (1), all predecessors of node $i_0$ evaluate to their exact true values in $M$'s run. Consequently, $F_{i_0}$ simulates time block $i_0$ faithfully, computes the true shift $\Delta_h = m^*_{(h, i_0)} \neq m_{(h, i_0)}$, and outputs `FAIL` in Step 4. Because every node $i \in \{i_0 + 1, \dots, B\}$ includes node $i - 1$ as a predecessor and Step 1 propagates `FAIL`, induction from $i_0$ to $B$ yields $\mathrm{val}(B) = \mathrm{FAIL}$. $\square$

### 5.3 Lemma 4: The Direct Reversible Bridge `bridge_CM`

**Lemma 4 (Direct Reversible $m$-Step Bridge Without LMT).**
*For every fixed $p$-tape TM $M$, every space bound $S$, every step count $m \ge 1$, and any block size $b \in [1, m]$, there is a clean reversible procedure `bridge_CM(s, t, m)` mapping $(C_s, C_t) \mapsto (C_s, C_t \oplus \delta^m(C_s))$ with all work space restored to blank, using extra space*
$$S_{\mathrm{bridge}} = O\!\left(b + \frac{m}{b} \log m + \log S\right) \text{ bits}$$
*and time*
$$T_{\mathrm{bridge}} = O(S) + \mathrm{poly}(S, m) \cdot 2^{O\!\left(b + \frac{m}{b} \log m\right)}.$$
*In particular, choosing $b := \min\!\big(m,\, \lceil \sqrt{m \log_2(m + 2)} \rceil\big)$ yields extra space $O(\sqrt{m \log m} + \log S)$ bits and time $\mathrm{poly}(S, m) \cdot 2^{O(\sqrt{m \log m})}$. When simulating directly from the initial input $x \in \{0, 1\}^n$ (without storing $C_s$ or $C_t$, writing only $f(x)$ to the output tape), the total space is $O(n + |f(x)| + \sqrt{m \log m})$ bits (or $O(n + \sqrt{m \log m})$ work-space bits excluding a write-only output tape).*

*Proof.*
**Reversible algorithm for `bridge_CM(s, t, m)`:**
1. *(Untouched outer cells.)* For each tape $h \in [p]$, sweep positions $z \in \{0, \dots, S - 1\}$ on read-only pebble $s$; whenever $z < P_h - B b$ or $z \ge P_h + (B + 1) b$, XOR symbol $C_s[h, z]$ directly into pebble $t[h, z]$ (these cells lie outside $\bigcup_{\rho = -B}^B \mathrm{Blk}(h, \rho)$ and cannot be reached by head $h$ in $m$ steps). Space: $O(\log S)$; time: $O(S)$.
2. *(Oblivious reversible loop over all $3^{p(B - 1)}$ candidate graphs $G'$.)* Maintain a reversible base-3 counter holding $G'$ ($O(p B)$ bits) and clean register-vectors $R_0, \dots, R_d \in \mathbb{F}_{2^w}^r$ initialized to $0$. For every $G'$ in lexicographic order:
   - *(a) Test $G'$:* Call Lemma 3's `Eval(root(R_{G'}(B)), 0)`. By Lemma 3(1), $R_0 = \mathrm{pack}(\mathrm{val}_{G'}(B))$ while $R_1 = \dots = R_d = 0$ and all internal stacks/scratch are blank.
   - *(b) Guarded reconstruction (fires for the unique $G' = G^*$):* Check bit $0$ of $R_0$ (`OK` vs `FAIL`). Although $R_0$ participates as a catalytic register during the nested calls `Eval(..., 1)` and `Eval^{-1}(..., 1)` below, Lemma 3(1) guarantees that $R_0$ is restored identically to its pre-call contents before each nested call returns—and in particular before the closing guard `fi (R_0[0] == 1)`—so the guarded block `if (R_0[0] == 1) ... fi (R_0[0] == 1)` preserves the guard invariant and is strictly reversible! Inside the guard:
     - XOR the final control state $q^{(B)}$ and final head positions $P_h + (r(h, B) + \tilde{\Delta}_h^{(B)}) b + \mathrm{off}_h^{(B)}$ (computed from $G'$ and $R_0$ into an $O(\log S)$-bit scratch register and uncomputed) into the state/head fields of pebble $t$.
     - For each tape $h \in [p]$ and each block index $\rho \in [-B, +B]$:
       - Compute $i^* := \max(\{0\} \cup \{j \in [B] : \rho \in W(h, j)\})$ and $\delta^* := \rho - r(h, i^*)$ (when $i^* > 0$) into clean $O(\log B)$-bit and $2$-bit registers with **zero history tape** in $O(\log B)$ space and $O(B)$ time via the exact same reversible backward scan as `prev` (accumulate $r_{\mathrm{cur}}$ forward to $r(h, B)$, test $j = B$, then loop $j = B - 1, \dots, 1$: $r_{\mathrm{cur}} \leftarrow r_{\mathrm{cur}} - m_{(h, j)}$, `if (best == 0 and |rho - r_cur| <= 1) best ^= j; off_star ^= (rho - r_cur) fi (best == j)`).
       - If $i^* = 0$: block $\mathrm{Blk}(h, \rho)$ was never visited during the $m$ steps; XOR every in-bounds cell $z \in \mathrm{Blk}(h, \rho) \cap [0, S - 1]$ directly from $C_s$ into pebble $t$.
       - If $i^* > 0$: call Lemma 3's `Eval(root(R_{G'}(i^*)), 1)` into target register $R_1$ (with $R_0$ used catalytically and restored identically upon return by Lemma 3(1)). Now $R_1 = \mathrm{pack}(\mathrm{content}(i^*))$. Since $\rho \in W(h, i^*)$ and head $h$ never visits block $\rho$ after time block $i^*$, sub-block $B_{h, \delta^*}^{(i^*)}$ of $R_1$ holds the exact final symbols of $\mathrm{Blk}(h, \rho)$ at step $m$. XOR every in-bounds cell $z \in \mathrm{Blk}(h, \rho) \cap [0, S - 1]$ from this sub-block of $R_1$ into pebble $t$. Then call `Eval^{-1}(root(R_{G'}(i^*)), 1)` to restore $R_1$ cleanly to $0$ (again restoring $R_0$ identically)!
       - Uncompute $(i^*, \delta^*)$ back to $0$ by reversing the backward scan.
   - *(c) Uncompute $R_0$:* Call `Eval^{-1}(root(R_{G'}(B)), 0)`, restoring $R_0 = 0$ cleanly regardless of whether the guard fired!
   - Increment the base-3 counter $G'$ (wrapping back to all-zeros after the last graph).

**Correctness & reversibility.** By Claim 1, the guard `R_0[0] == 1` fires for **exactly one** graph $G' = G^*$. Since the blocks $\mathrm{Blk}(h, \rho)$ for $\rho \in [-B, +B]$ partition $[P_h - B b, P_h + (B + 1)b - 1]$ into pairwise disjoint intervals, every tape cell $z \in [0, S - 1]$ is XORed into pebble $t$ **exactly once** (either in Step 1 if outside the window, or inside Step 2(b) on $G^*$), with its exact final symbol in $\delta^m(C_s)$, and the state and head fields are XORed once with their exact final values. Every scratch register, counter, and $R_0, \dots, R_d$ ends completely blank, and every step is locally reversible.

**Space & time.** Since $d = 3p + 1 = O(1)$, $\ell = O(b)$, $S_F, T_F = O(b)$ (thanks to pre-fetching $\mathrm{meta}(i)$), $h \le B = \lceil m / b \rceil$, $N_{\mathrm{id}} = O(\log B) = O(\log m)$, $S_{\mathrm{nav}} = O(\log m)$, $T_{\mathrm{nav}} = O(B)$, $S_{\mathrm{leaf}} = O(\log S + \log m)$, and $T_{\mathrm{leaf}} = O(S + b)$ (with zero history tape in both navigation and leaf evaluation, avoiding any $O(S)$ space leak), Lemma 3 gives extra space $O(b + B \log m + \log S) = O(b + \frac{m}{b} \log m + \log S)$ bits (noting the base-3 counter $G'$ takes only $O(B) = o(B \log m)$ bits). The outer loop executes $3^{p(B - 1)} = 2^{O(B)}$ iterations, plus at most $O(p B)$ final-block queries inside the unique true iteration, each taking Lemma 3 time $2^{O(B \log b + b)} \cdot \mathrm{poly}(S, m) = \mathrm{poly}(S, m) \cdot 2^{O(b + \frac{m}{b} \log m)}$. Setting $b = \min(m, \lceil \sqrt{m \log_2(m + 2)} \rceil)$ balances $b$ and $\frac{m}{b} \log m$ at $\Theta(\sqrt{m \log m})$.

For the $k = 0$ (no-pebble) specialization starting directly from $x \in \{0, 1\}^n$ (with $P_h = 0$ and $n \le S \le T = m$), source leaves scan read-only $x$ directly with zero history tape in $S_{\mathrm{leaf}} = O(\log n + \log m)$ space and $T_{\mathrm{leaf}} = O(n + b)$ time, and Step 2(b) writes the output-tape blocks $\rho = 0, 1, \dots, B$ in a single left-to-right pass onto the output tape, using total space $O(n + |f(x)| + \sqrt{m \log m})$ bits (or $O(n + \sqrt{m \log m})$ work-space bits if the write-only output tape is excluded). $\square$

---

## 6. Proof of Theorem 1 and Corollary 1

### 6.1 Proof of Theorem 1

Let $M$ run in time $T$ and space $S$, and fix branching factor $r \ge 2$ and recursion depth $\ell \ge 0$, setting $L := r^\ell$ segments of length $m := \lceil T / L \rceil$ (for Part (1), $r = 2$, $\ell = k$, $L = 2^k$; for Part (2), given $\varepsilon > 0$, choose constant $r = \lceil 2^{1/\varepsilon} \rceil + 1$ so $\log_r(2r - 1) < 1 + \frac{1}{\log_2 r} \le 1 + \varepsilon$, and set $\ell = \lceil \log_r L \rceil$ so $r^\ell = \Theta_\varepsilon(L)$ and $(2r - 1)^\ell \le O_\varepsilon(L^{1+\varepsilon})$).

**Special case $L = 1$ ($k = 0$, $m = T$).**
- If $\sqrt{T \log T} \le S$: run the no-pebble version of Lemma 4 (`bridge_CM` with $m = T$), using total space $O(n + |f(x)| + \sqrt{T \log T})$ (or work space $O(n + \sqrt{T \log T})$ excluding a write-only output tape written in a single left-to-right pass) and time $\mathrm{poly}(S, T) \cdot 2^{O(\sqrt{T \log T})}$, cleanly without LMT.
- If $\sqrt{T \log T} > S$: run Lange–McKenzie–Tapp (2000) (BTV01 §4), using space $O(S)$ and time $2^{O(S)}$.
Combined: total space $O(n + |f(x)| + \min(\sqrt{T \log T}, S))$ (work space $O(n + \min(\sqrt{T \log T}, S))$ excluding a write-only output tape) and time $\mathrm{poly}(S, T) \cdot 2^{O(\min(\sqrt{T \log T}, S))} = 2^{O(\min(\sqrt{T \log T}, S))}$.

**General case $L \ge 2$ ($k \ge 1$).**
We run $r$-ary recursive Bennett reversible pebbling (Bennett 1989; Levine–Sherman 1990; Williams 2000 Theorem 3.4; BTV01 §3.3 for $r = 2$). Allocate $P := (r - 1)\ell + 1$ work-pebble slots (each holding an $O(S)$-bit configuration of $M$), plus slot $-1$ holding $C_0(x)$ (read directly from $x$, or copied reversibly in $O(S)$ space). The recursive involution `Pebble(s, t, depth)` uses $(r - 1)\cdot\mathrm{depth}$ free pebble slots to map $(C_s, C_t) \mapsto (C_s, C_t \oplus \delta^{m \cdot r^{\mathrm{depth}}}(C_s))$ while leaving all intermediate pebbles blank:
- For $\mathrm{depth} = 0$: invoke `bridge(s, t, m)`.
- For $\mathrm{depth} \ge 1$: allocate $r - 1$ intermediate free slots $u_1, \dots, u_{r-1}$; recursively call `Pebble(s, u_1, depth-1)`, `Pebble(u_1, u_2, depth-1)`, ..., `Pebble(u_{r-2}, u_{r-1}, depth-1)`, `Pebble(u_{r-1}, t, depth-1)` (total $r$ forward calls); then uncompute `Pebble^{-1}(u_{r-2}, u_{r-1}, depth-1)`, ..., `Pebble^{-1}(s, u_1, depth-1)` ($r - 1$ reverse calls, restoring $u_1, \dots, u_{r-1}$ to blank).

The full clean reversible simulation consists of three phases:
1. Call `Pebble(-1, target, \ell)` to place $C_{m \cdot r^\ell} = \delta^T(C_0(x))$ into the target pebble slot (with all $(r - 1)\ell$ intermediate pebbles blank).
2. Reversibly XOR the output $f(x)$ from the target pebble onto the output tape.
3. Call `Pebble^{-1}(-1, target, \ell)` to restore the target pebble (and all work tapes) back to completely blank, leaving $\langle x, f(x) \rangle$.

By induction on $\ell$, the total number of calls to `bridge` is $2 \cdot (2r - 1)^\ell$ (for $r = 2$: $2 \cdot 3^k$), and the pebble storage is $P \cdot O(S) = O((r - 1)\ell S + S)$ bits (for $r = 2$: $S(1 + O(k))$ bits; or $(k + O(1))S$ cells under BTV01 §3.3's enlarged tape alphabet $\Sigma' = \Sigma^p \times \{0, 1\}^p$ packing all $p$ tapes and head markers into $S + O(1)$ cells per pebble). Laying out the pebble slots along the work tape in increasing order of recursion depth $0, 1, \dots, \ell$ (with slot $-1$ at offset $0$ and the $(r - 1)$ slots allocated at recursion level $j + 1$ placed at tape offset $O((j + 1)(r - 1)S)$), each slot at level $j + 1$ participates as an endpoint in at most $O_r\!\left((2r - 1)^{\ell - 1 - j} \cdot 2^j\right)$ base `bridge` calls (since a `depth`-$j$ call touches its left endpoint $2^j$ times and its right endpoint once); because $\sum_{j=0}^{\infty} (j + 1)\big(\frac{2}{2r - 1}\big)^j = O(1)$ for every $r \ge 2$, the total head-seek time across all $2(2r - 1)^\ell$ calls amortizes to $O_r(S \cdot (2r - 1)^\ell)$ (and $O(S \cdot 3^k)$ for $r = 2$), with no extra factor of $k$ or $\ell$.

We instantiate `bridge(s, t, m)` (for $L \ge 2$, i.e. $k \ge 1$) according to the regime of $m$ relative to $S'_{\mathrm{peb}} := ((r-1)\ell + 1) S$:
- **Case A ($m \le S'_{\mathrm{peb}}$):** Use Bennett's (1973) history-tape bridge: run $M$ forward $m$ steps from a clean copy of $C_s$ while recording each transition index on a history tape of $O(m) \le O(S'_{\mathrm{peb}})$ bits, XOR the final configuration into pebble $t$, and uncompute backward $m$ steps erasing both the copy and the history tape. Extra space: $O(S + m) = O(S'_{\mathrm{peb}})$; per-call computation time $O(S + m)$, and together with the depth-ordered pebble tape layout $0, 1, \dots, k$ above, total simulation time $O((S + m) \cdot 3^k)$ (resp. $O_\varepsilon((S + m) \cdot L^{1+\varepsilon})$).
- **Case B ($S'_{\mathrm{peb}} < m$ and $\sqrt{m \log m} \le S$):** Use our direct reversible bridge `bridge_CM(s, t, m)` from Lemma 4 (no LMT!). Extra space: $O(\sqrt{m \log m} + \log S) = O(S) \le O(S'_{\mathrm{peb}})$; time: $\mathrm{poly}(S, m) \cdot 2^{O(\sqrt{m \log m})}$.
- **Case C ($\sqrt{m \log m} > S$):** Use Lange–McKenzie–Tapp's (2000) modular step-counted configuration-tree Euler-tour bridge (Williams 2000 Corollary 3.1; BTV01 §5): with an $O(\log m)$-bit step counter appended to configurations, the configuration graph of $m$-step runs from $C_s$ is acyclic and has at most $m \cdot 2^{O(S)} \le 2^{O(S)}$ vertices (since $m \le T \le 2^{O(S)}$), giving extra space $O(S + \log m) = O(S)$ and time $\mathrm{poly}(S) \cdot 2^{O(S)}$.

In all three cases, the extra space of `bridge` is absorbed into the pebble space $O((r-1)\ell S + S)$ (and into $(k + O(1))S$ cells under the enlarged alphabet $\Sigma'$), and the total time is $2(2r - 1)^\ell$ times the amortized bridge time, establishing Parts (1)–(3) of Theorem 1. $\square$

*(Remarks: (i) Converting the constant-tape RTM of Theorem 1 to a 1-tape RTM multiplies time by at most $O(S')$ while preserving space $O(S')$; this factor is absorbed into $\mathrm{poly}(S, m)$ in Cases B–C, while in Case A it gives $O(S'(S + m) \cdot 3^k)$ (resp. $O_\varepsilon(S'(S + m) \cdot L^{1+\varepsilon})$). (ii) For unknown running time $T$, BTV01 §5.3's standard doubling schedule $t = 2, 4, 8, \dots$ applies with $O(\log T)$ counter space, adding a constant factor in Case B, up to an $O(\log T)$ factor in Case A (across doublings with $t/2^k \le S$), and at most $O(\log T) = O(S)$ in Case C (absorbed into $\mathrm{poly}(S)$). (iii) Replacing the 1D 3-window block graph by Williams (2025, Theorem 1.5)'s $d$-dimensional block graph immediately generalizes the bridge exponent to $O(((m \log m)^{1 - 1/(d+1)}))$ for $d$-dimensional multitape TMs.)*

### 6.2 Proof of Corollary 1

Let $S \cdot \omega(\log S) \le T \le S^2 \cdot 2^{o(\log S)}$, and define $g(S) := \max(0, \lceil \log_2(T / S^2) \rceil) = o(\log S)$. We split into two exhaustive subcases:
- If $T \le S^2 / \log^2 S$: taking $k = 0$ in Theorem 1 already achieves $S' = O(n + |f(x)| + \sqrt{T \log T}) = O(n + |f(x)| + S / \sqrt{\log S}) = O(S) = o(S \log(T/S))$ (and strictly $o(S)$ when $n + |f(x)| = o(S)$, e.g., for decision problems, or unconditionally in work space excluding a write-only output tape) and $T' = 2^{O(\sqrt{T \log T})} = 2^{O(S / \sqrt{\log S})} = 2^{o(S)}$.
- If $S^2 / \log^2 S < T \le S^2 \cdot 2^{o(\log S)}$: then $\log_2(T / S) \ge (1 - o(1)) \log_2 S$. Choosing
  $$k := g(S) + \lceil 2 \log_2 \log_2 S \rceil + \big\lfloor \sqrt{\log_2 S} \big\rfloor = o(\log S) = o(\log(T/S)),$$
  Theorem 1 yields:
  1. Space: $S' = O(k S) = o(S \log(T/S))$ (strictly less than Bennett 1989's $\Omega(S \log(T/S))$ threshold).
  2. Segment length: $m = \lceil T / 2^k \rceil \le \frac{S^2 \cdot 2^{g(S)}}{2^{g(S)} \cdot (\log_2 S)^2 \cdot 2^{\lfloor \sqrt{\log_2 S} \rfloor}} + 1 = \frac{S^2}{(\log_2 S)^2 \cdot 2^{\lfloor \sqrt{\log_2 S} \rfloor}} + 1$.
  3. Bridge exponent: for all sufficiently large $S$ (where $m \le S^2$ and $\log_2 m \le 2 \log_2 S$), $\sqrt{m \log_2 m} \le \left(\frac{S}{\log_2 S \cdot 2^{\frac{1}{2}\lfloor \sqrt{\log_2 S} \rfloor}} + 1\right) \sqrt{2 \log_2 S} = O\!\left(\frac{S}{\sqrt{\log S} \cdot 2^{\frac{1}{2}\sqrt{\log S}}}\right) = o(S)$.
  4. Total time: since $3^k = 2^{o(\log S)} = S^{o(1)}$, we have $T' = \mathrm{poly}(S) \cdot 3^k \cdot 2^{O(\sqrt{m \log m})} = 2^{o(S)}$.

Finally, at $T = S^2 \cdot 2^{\lfloor \sqrt{\log_2 S} \rfloor}$ with $s := \lfloor \sqrt{\log_2 S} \rfloor$ and $k = 2 s$ (for $\log_2 S \ge 49$, verified exactly in `verify.py` Test 7), $m = S^2 / 2^s$, so $\sqrt{m \log_2 m} = S \sqrt{(2 \log_2 S - s) / 2^s} < S$ and $k < \log_2(T / S) = \log_2 S + s$, while direct Williams (2025) + LMT (2000) without pebbling has $\sqrt{T \log_2 T} = S \cdot 2^{s/2} \sqrt{2 \log_2 S + s} > S (\log_2 S + s)$, strictly exceeding even Bennett's space bound and LMT's $2^{O(S)}$ time bound. $\square$

---

## 7. Proof of Theorem 2 and Corollary 2 (Single-Tape Refinement)

For a **single-tape** deterministic TM $M$ ($p = 1$, BTV01 §6's model), we remove the $\sqrt{\log m}$ factor from Lemma 4 by replacing the 3-window block graph with an offset-averaged Hopcroft–Ullman (1968) crossing-sequence bridge `bridge_HU(s, t, m)`.

**Lemma 5 (Single-Tape $O(\sqrt{m} + \log S)$-Space Deterministic Cell Evaluator and Reversible Bridge `bridge_HU`).**
*Let $M$ be a single-tape halting deterministic TM with state set $Q$ and alphabet $\Sigma$, space bound $S$, arbitrary read-only starting configuration $C_s$ (head at $P \in [0, S - 1]$), and step count $m \ge 1$. Then there is a clean reversible bridge `bridge_HU(s, t, m)` mapping $(C_s, C_t) \mapsto (C_s, C_t \oplus \delta^m(C_s))$ using extra space $O(\sqrt{m} + \log S)$ bits and time $\mathrm{poly}(S, m) \cdot 2^{O(\sqrt{m})}$.*

*Proof.*
Set $w := \max(1, \lfloor \sqrt{m} \rfloor)$ and $L_{\max} := \lfloor m / w \rfloor \le \lfloor \sqrt{m} \rfloor + 2 \le \sqrt{m} + 2$ (since writing $a := \lfloor \sqrt{m} \rfloor \ge 1$ gives $m \le (a + 1)^2 - 1 = a^2 + 2a$, hence $\lfloor m / a \rfloor \le a + 2$, tight at $m = a^2 + 2a$). During the $m$-step run of $M$ from $C_s$, the single tape head performs at most $m$ boundary crossings across all cell boundaries $b \in \mathbb{Z}$ (where boundary $b$ lies between cells $b - 1$ and $b$). Partitioning all boundaries into $w$ congruence classes modulo $w$ centered at $P$:
$$\sum_{r = 0}^{w - 1} \sum_{k \in \mathbb{Z}} \mathrm{cross}(P + k w + r) \le m \implies \exists\, r^* \in \{0, \dots, w - 1\} \;\text{ with }\; \sum_{k \in \mathbb{Z}} \mathrm{cross}(P + k w + r^*) \le \left\lfloor \frac{m}{w} \right\rfloor = L_{\max}.$$

For any fixed offset $r \in \{0, \dots, w - 1\}$, partition $\mathbb{Z}$ into width-$w$ blocks $I_k(r) := [P + k w + r,\, P + (k + 1) w + r - 1]$ ($k \in \mathbb{Z}$). Let $k_0 := \lfloor -r / w \rfloor$ be the block containing $P$. A **chronological crossing sequence** of length $L \le L_{\max}$ is a list $\sigma = ((d_1, q_1), \dots, (d_L, q_L)) \in (\{-1, +1\} \times Q)^L$, encoded in $O(L_{\max} \log |Q|) = O(\sqrt{m})$ bits. Observe that $\sigma$ completely determines the sequence of visited block indices $k_0, k_1, \dots, k_L$ via $k_j = k_{j-1} + d_j$, and for every visited block $k \in [k_{\min}, k_{\max}]$ (note $|k| \le L + 1 = O(\sqrt{m})$), $\sigma$ completely specifies every visit to block $k$ (its entry position—$P$ for the very first visit, left edge $0$ if $d_j = +1$, right edge $w - 1$ if $d_j = -1$—its entry state, and for every non-final visit the claimed exit direction $d_{j+1}$ and exit state $q_{j+1}$).

**Deterministic $O(\sqrt{m} + \log S)$-space verifier `Verify(C_s, r, \sigma)`:**
1. Initialize step accumulator $\mathrm{tot} := 0$ ($O(\log m)$ bits). For each visited block index $k$ appearing in $(k_0, \dots, k_L)$ (processed in increasing order $k = k_{\min}, \dots, k_{\max}$ without needing to store a set of visited blocks—just scan $(k_0, \dots, k_L)$ for occurrences of $k$):
   - Copy the $w$ initial cells of $I_k(r)$ from read-only $C_s$ into a $w$-cell scratch tape (substituting $\bot$ outside $[0, S - 1]$).
   - Replay all non-final visits to block $k$ in chronological order: for each visit, while the head remains inside $I_k(r)$, first check that the current state satisfies $\mathrm{st} \neq q_{\mathrm{halt}}$ and the scanned cell is not $\bot$ (otherwise abort and reject), then simulate one step of $M$ on the $w$-cell scratch tape and increment $\mathrm{tot} \leftarrow \mathrm{tot} + 1$ inside the inner loop (aborting and rejecting immediately if $\mathrm{tot} > m$, which guarantees termination even if a bogus visit enters a local cycle). Once the head exits $I_k(r)$, verify that the exit direction and post-step state match the next crossing $(d_{j+1}, q_{j+1})$ in $\sigma$. *(Checking $\mathrm{st} = q_{\mathrm{halt}}$ before stepping while still inside $I_k(r)$ ensures we never reject a valid transition that simultaneously crosses a block boundary and enters $q_{\mathrm{halt}}$, while still rejecting any spurious non-final visit that enters or stalls in $q_{\mathrm{halt}}$.)*
2. Let $k_{\mathrm{fin}} := k_L$ be the final block and $\mathrm{rem} := m - \mathrm{tot}$. Reject if $\mathrm{rem} < 0$. Replay block $k_{\mathrm{fin}}$ once more from $C_s$: run all its non-final visits as above (without changing $\mathrm{tot}$), verify that the entry cell of the final visit is not $\bot$, and then run its final visit for exactly $\mathrm{rem}$ steps (self-looping in place once $q_{\mathrm{halt}}$ is reached), rejecting if the head exits $I_{k_{\mathrm{fin}}}(r)$ or lands on $\bot$. Accept if all checks pass.

**Uniqueness for fixed $r$:** Because $M$ is deterministic, gluing together the verified local replays of all blocks $k \in [k_{\min}, k_{\max}]$ in the chronological order dictated by $\sigma$ yields a valid $m$-step execution of $M$ starting from $C_s$ whose boundary crossings across $\{P + k w + r\}$ are precisely $\sigma$. By determinism of $M$, this execution is unique; hence for any fixed $r$, *at most one* $\sigma$ of length $\le L_{\max}$ is accepted by `Verify(C_s, r, \sigma)`. Moreover, by the averaging inequality above, at least one $r \in \{0, \dots, w - 1\}$ admits an accepted $\sigma$.

**Deterministic $O(\sqrt{m} + \log S)$-space cell evaluator `EvalCell(C_s, m, idx)`:**
Given an index `idx` (specifying either a tape position $z \in [P - m, P + m] \cap [0, S - 1]$, the final state, or the final head position), enumerate $r = 0, 1, \dots, w - 1$ and all $\sigma$ of length $0 \le L \le L_{\max}$ in lexicographic order until finding the *first* accepted pair $(r^*, \sigma^*)$. Replay the unique block $k$ containing `idx` (or $k_{\mathrm{fin}}$ for state/head) using `rem` for the final visit, and output the exact final value at `idx`. Total deterministic space (with $C_s$ read-only): $O(w + L_{\max} + \log m + \log S) = O(\sqrt{m} + \log S)$ bits.

**Reversible wrapping via LMT:** Apply Lange–McKenzie–Tapp (2000) to the space-$O(\sqrt{m} + \log S)$ deterministic machine `EvalCell(C_s, m, idx)` (treating $C_s$ and `idx` as read-only inputs): each call cleanly XORs the final value of `idx` into pebble $t$ in extra space $O(\sqrt{m} + \log S)$ bits and time $2^{O(\sqrt{m} + \log S)} = \mathrm{poly}(S) \cdot 2^{O(\sqrt{m})}$. Looping reversibly over all $O(m)$ positions `idx` in $[P - m, P + m] \cap [0, S - 1]$ (plus state and head) and XORing untouched positions outside $[P - m, P + m]$ directly from $C_s$ into $t$ yields `bridge_HU(s, t, m)` with extra space $O(\sqrt{m} + \log S)$ and time $\mathrm{poly}(S, m) \cdot 2^{O(\sqrt{m})}$. $\square$

**Proof of Theorem 2 and Corollary 2.**
Substitute Lemma 5 (`bridge_HU`) in place of Lemma 4 (`bridge_CM`) in the proof of Theorem 1 (§6.1): this replaces $\sqrt{m \log m}$ by $\sqrt{m}$ everywhere, yielding Theorem 2 (with the same $k = 0$ no-pebble specialization $S' = O(n + |f(x)| + \min(\sqrt{T}, S))$ and $k \ge 1$ Bennett-1973 branch restriction). For Corollary 2, let $M$ be a single-tape TM running in time $T \le c_0 S^2$ and space $S$, and let $c_1 = c_1(M) > 0$ be the constant (depending only on the fixed machine $M$) in the exponent $2^{c_1 \sqrt{m}}$ of Theorem 2. Given any $\varepsilon > 0$, choose the fixed constant $k := \left\lceil 2 \log_2\!\left(\frac{2 c_1 \sqrt{c_0}}{\varepsilon}\right) \right\rceil$. Then $m = \lceil T / 2^k \rceil \le \frac{\varepsilon^2}{4 c_1^2} S^2 + 1$, so $c_1 \sqrt{m} \le \frac{\varepsilon}{2} S + O(1)$, space is $S' = S(1 + O(k)) = O_\varepsilon(S)$, and time is $\mathrm{poly}(S) \cdot 3^k \cdot 2^{\frac{\varepsilon}{2} S + O(1)} \le 2^{\varepsilon S}$ for all sufficiently large $S$. $\square$

---

## 8. Exact Mechanical Verification and Remaining Open Questions

### 8.1 Exact Pure-Stdlib Verification (`verify.py`)

The companion script `verify.py` (strictly pure-stdlib exact integer/rational arithmetic using `int`, `Fraction`, `itertools`, `dataclasses`, `math.isqrt`; zero `float`, `complex`, `/`, `**`, `pow()`, `random`, or third-party packages) mechanically verifies every component of the proof via 7 tests:
1. **Test 1 (Lemma 1):** Verifies the lifting-the-exponent congruence and exact multiplicative order $\mathrm{ord}_{3^k}(2) = 2 \cdot 3^{k-1}$ for $k = 1, \dots, 20$; Rabin irreducibility of $P_a(X)$ over $\mathbb{F}_2$ for $a = 0, 1, 2, 3$ ($w = 2, 6, 18, 54$); exhaustive agreement of our zero-scratch Toffoli multiply-accumulate rule with field multiplication and reversible in-place scaling on $\mathbb{F}_{2^2}, \mathbb{F}_{2^6}$ (and boundary samples on $\mathbb{F}_{2^{18}}, \mathbb{F}_{2^{54}}$).
2. **Test 2 (Lemma 2):** Exhaustively verifies the linearized subspace indicator $\chi_a(y) = L_u(y)(c_u(y + a))^{-1}$ against the direct product definition for all $u \in \{1, 2, 3, 4\}$, $a \in W_u$, $y \in \mathbb{F}_{2^6}$, and verifies the affine-subspace Lagrange weights $\lambda_\alpha = \frac{L_v(X^v)}{c_v \alpha}$ on the complete monomial basis $\{1, z, \dots, z^{2^v - 1}\}$ for $v = 1, \dots, 5$ in $\mathbb{F}_{2^6}$ and $v = 1, \dots, 8$ in $\mathbb{F}_{2^{18}}$.
3. **Test 3 (Lemma 3):** Executes the full catalytic reversible Cook–Mertz evaluator `R-CM` on an explicit bijective register machine starting from nonzero arbitrary catalytic garbage $(\tau_0, \dots, \tau_d)$ on height-$2$ (multi-bit packed $u = 2$) and height-$3$ nonlinear trees, verifying exact target XOR, exact catalytic restoration of every non-target register, and exact step-by-step inversion of the complete logged primitive instruction sequence.
4. **Test 4 (Lemma 4):** Verifies exhaustive uniqueness (`valid_count == 1`) of the 3-window block graph $G^*$ and bit-for-bit full-configuration reconstruction $\delta^m(C_s)$ on concrete irreversible 1-tape and 2-tape TMs (including $S < 2m$, early halting, and arbitrary intermediate head positions), and executes the **full catalytic reversible Cook–Mertz machine `R-CMW`** with nonzero garbage across all $3^{B-1}$ candidate graphs of a concrete irreversible erasing TM.
5. **Test 5 (Theorem 1):** Runs end-to-end binary ($r = 2$) and $r$-ary ($r = 3$) Bennett reversible pebbling calling the 3-window bridge (`compute` $\to$ `copy output` $\to$ `uncompute`) on all $2^4 = 16$ inputs of an irreversible 1-tape erasing TM and on a 2-tape irreversible TM, verifying exact outputs, exact pebble/call counts ($(r-1)\ell + 1$ and $(2r-1)^\ell$), input preservation, and identically zero final work tapes.
6. **Test 6 (Lemma 5 / Theorem 2):** Verifies the single-tape Hopcroft–Ullman offset-averaging crossing-sequence decomposition ($L \le L_{\max} = \lfloor m / w \rfloor \le \lfloor \sqrt{m} \rfloor + 2$), independent $O(\sqrt{m})$-space block replay from both initial and intermediate configurations across multiple inputs and step counts $m$, **exhaustive small-$m$ uniqueness over all offsets $r \in [0, w - 1]$ and all candidate sequences $\sigma'$ of length $\le L_{\max}$**, and a **halting-on-boundary-crossing regression test** (verifying unique acceptance when a transition simultaneously crosses a block boundary and enters $q_{\mathrm{halt}}$, plus local-loop `tot > m` rejection).
7. **Test 7 (Lemma 3 & Corollary 1 exact integer bounds):** Verifies the universal bit-packing inequality $(d + 1) r w < 18 d (\ell + \lceil \log_2(d \ell) \rceil)$ across $d \in \{1, 2, 4, 7, 10, 100, 10000\}$ and $\ell \in \{1, 2, 3, 5, 10, 50, 200, 1000, 5000\}$ ($d \ell \ge 4$), and verifies the exact integer dominance inequalities of Corollary 1 across $T = S^2$ and $T = S^2 \cdot 2^{\lfloor \sqrt{\log_2 S} \rfloor}$ for $\log_2 S \in \{49, 64, 100, 256, 1024\}$.

### 8.2 Remaining Open Questions

1. **Superquadratic regime $T \ge S^{2 + \Omega(1)}$:** When $T = S^3$ (or $T = 2^{\sqrt{S}}$) and $S' = o(S \log(T/S))$, every segment of length $m = T / 2^{\Theta(S'/S)}$ still exceeds $S^2$, so $\sqrt{m \log m} > S$ and Theorem 1 falls back to LMT's $2^{O(S)}$ time. Breaking $2^{O(S)}$ time in $o(S \log(T/S))$ space for $T = S^3$—or achieving almost-linear time and almost-linear space simultaneously—remains open and, by Frank–Ammer (1998), would require non-relativizing techniques even relative to length-$S$ oracles.
2. **Unconditional time–space lower bounds:** Proving any unconditional separation between $\mathsf{DTISP}(T, S)$ and $\mathsf{RTISP}(T', S')$ beyond BTV01 Theorem 2 (without an oracle and with input counted in space) remains open.

---

## References

- C. H. Bennett (1973), *Logical reversibility of computation*, IBM J. Res. Develop. 17(6):525–532.
- C. H. Bennett (1989), *Time/space trade-offs for reversible computation*, SIAM J. Comput. 18(4):766–776.
- H. Buhrman, J. Tromp, and P. Vitányi (2001), *Time and space bounds for reversible simulation*, `arXiv:quant-ph/0101133v2`; ICALP 2001 / *J. Phys. A: Math. Gen.* 34(35):6821–6830.
- J. Cook and I. Mertz (2024/2025), *Tree evaluation is in space $O(\log n \cdot \log \log n)$*, STOC 2024, pp. 1268–1278 (`doi:10.1145/3618260.3649664`); *SIAM J. Comput.* (2025, `doi:10.1137/24M1690126`); ECCC TR23-174.
- M. P. Frank and M. J. Ammer (1998 / 2017), *Relativized separation of reversible and irreversible space-time complexity classes*, `arXiv:1708.08480`.
- O. Goldreich (2024/2025), *On the Cook–Mertz tree evaluation procedure*, ECCC TR24-109 (2024) / LNCS 15700 (2025).
- J. E. Hopcroft, W. J. Paul, and L. G. Valiant (1977), *On time versus space*, J. ACM 24(2):332–337 (prelim. FOCS 1975).
- J. E. Hopcroft and J. D. Ullman (1968), *Relations between time and tape complexities*, J. ACM 15(3):414–427.
- K.-J. Lange, P. McKenzie, and A. Tapp (2000), *Reversible space equals deterministic space*, J. Comput. System Sci. 60(2):354–367 (prelim. CCC 1997).
- R. Y. Levine and A. T. Sherman (1990), *A note on Bennett's time-space trade-off for reversible computation*, SIAM J. Comput. 19(4):673–677.
- M. Li, J. Tromp, and P. Vitányi (1998), *Reversible simulation of irreversible computation*, Physica D 120:168–176.
- R. Williams (2000), *Space-efficient reversible simulations*, DIMACS REU Report (Sept. 22, 2000).
- R. R. Williams (2025/2026), *Simulating time with square-root space*, STOC 2025, pp. 13–23 (`doi:10.1145/3717823.3718225`); *J. ACM* 73(3):16:1–16:25 (2026, `doi:10.1145/3798104`); `arXiv:2502.17779`, ECCC TR25-017.
