# Resolution of Aaronson (2005) §8 Problem 3: A Relativization Barrier for Improving Bshouty et al.'s $O(n/\log n)$ Circuit-Minimization Approximation Ratio

## 1. Exact Primary-Source Statements & Summary of Results

We address the open problems posed in **Scott Aaronson**, *"Oracles Are Subtle But Not Malicious"*, *Proc. 20th IEEE Conference on Computational Complexity (CCC 2005)* / *Theory of Computing* 2(4):67–94 (2006), `arXiv:cs/0504048v1` (`tools/.arxiv_cache/eprint/cs_0504048/subtle.tex`, Section 8 *Open Problems*, lines 1577–1593):

> **Problem 3 (`subtle.tex` L1577–1586):** As mentioned in Section \ref{PARINTRO}, Bshouty et al.'s algorithm does not find a *minimal* circuit for a Boolean function $f$, but only a circuit within an $O(n/\log n)$ factor of minimal. [Footnote: Actually, the algorithm as we stated it gives an $O(n)$ approximation ratio, but we can improve it to $O(n/\log n)$ by replacing "at least a $1/3$ fraction" by "at least a $1/\operatorname{poly}(n)$ fraction."] Can we improve this approximation ratio, or alternatively, show that doing so would require nonrelativizing techniques?

> **Problem 4 (`subtle.tex` L1588–1593):** Is black-box learning possible in $\mathsf{P}_{||}^{\mathsf{NP}}$ or $\mathsf{ZPP}_{||}^{\mathsf{NP}}$, under some computational assumption that we actually believe (for example, a derandomization assumption)? Alternatively, can we show that black-box learning is *impossible* in $\mathsf{P}_{||}^{\mathsf{NP}}$ under some plausible computational assumption?

### What Is Established Here

1. **Complete Resolution of Problem 3 (Theorem 1):** We settle Problem 3 unconditionally in the second (barrier) direction: **improving Bshouty et al.'s $O(n/\log n)$ approximation ratio in $\mathsf{ZPP}^{\mathsf{NP}}$ — and indeed even in $\mathsf{BPP}^{\mathsf{NP}}$ — requires nonrelativizing techniques.** Specifically, we construct a single oracle $A \subseteq \{0,1\}^*$ relative to which, under *both* standard oracle-circuit size conventions (fan-in/wire size $\mathrm{size}_W^A$ and unit-cost gate size $\mathrm{size}_G^A$), no $\mathsf{BPP}^{\mathsf{NP}^A}$ (hence no $\mathsf{ZPP}^{\mathsf{NP}^A}$ or $\mathsf{P}^{\mathsf{NP}^A}$) algorithm achieves any approximation ratio $\alpha(n) = o(n/\log n)$ for:
   - **(1) Black-box exact learning** of $A$-oracle circuits in $\mathsf{BPP}^{\mathsf{NP}^{A,f}}$ (Aaronson Definition 9, `subtle.tex` L1328–1338);
   - **(2) Search circuit minimization** given an explicit $A$-oracle circuit $C$ in $\mathsf{BPP}^{\mathsf{NP}^A}$ (`subtle.tex` L396–405);
   - **(3) Gap-decision circuit minimization** (distinguishing $\mathrm{size}^A(C) \le s$ from $\mathrm{size}^A(C) > \alpha(n)\cdot s$) in $\mathsf{BPP}^{\mathsf{NP}^A}$.
   The proof yields an exact time-exponent trade-off: against any machine running in polynomial time $L^d$, we obtain an inapproximability ratio of $\Omega(n/(d\log n))$, matching the $\Theta(n/(c\log n))$ scaling of Bshouty et al.'s relativizing algorithm with halving threshold $\varepsilon = n^{-c}$.
2. **Scope Note on Problem 4 (Proposition 2):** Problem 4 itself remains open and is *not* claimed to be settled. For completeness, Section 7 records a clean structural observation linking Problem 4 to succinct circuit minimization (black-box learning in $\mathsf{P}_{||}^{\mathsf{NP}}$ with output size $(n+s)^c$ places $(n+s)^c$-gap succinct circuit minimization in $\mathsf{P}_{||}^{\mathsf{NP}}$ via the Buss–Hay parallel-round collapse) and identifies the precise quantifier obstructions in both directions.

---

## 2. Formal Definitions & Models

### 2.1. $A$-Oracle Boolean Circuits and Size Conventions

Fix an oracle $A \subseteq \{0,1\}^*$, identified with its characteristic function $A : \{0,1\}^* \to \{0,1\}$. An **$A$-oracle Boolean circuit** $D$ on $n$ input bits $x = (x_1, \dots, x_n) \in \{0,1\}^n$ is a finite directed acyclic graph whose nodes are labeled from:
- $n$ input nodes $x_1, \dots, x_n$ (fan-in $0$),
- standard Boolean gates from the complete binary basis $B_2$ of all $16$ functions $\{0,1\}^2 \to \{0,1\}$ (which includes constant $0$, constant $1$, $\neg$, $\land$, $\lor$, $\oplus$; fan-in $\le 2$),
- **$A$-oracle gates**, where an $A$-oracle gate of fan-in $\ell \ge 1$ takes an ordered tuple of $\ell$ input wires $(u_1, \dots, u_\ell)$ and outputs $A(u_1 u_2 \cdots u_\ell) \in \{0,1\}$,

together with a designated output node. The Boolean function computed by $D$ relative to $A$ is denoted $D^A : \{0,1\}^n \to \{0,1\}$.

We work simultaneously under both standard oracle-circuit size measures:
1. **Fan-in / wire size $\mathrm{size}_W(D)$** (the standard convention in Wilson 1985 and Aaronson 2005): each input node and each $B_2$ gate contributes $1$, and each $A$-oracle gate of fan-in $\ell$ contributes $\ell$. (Every oracle gate automatically has fan-in $\le \mathrm{size}_W(D)$; the same asymptotic bounds hold if one counts total gates plus total wires, since $\text{gates}+\text{wires}$ exceeds $\mathrm{size}_W(D)$ by at most a factor of $3$, and our upper bound $9n^2$ below holds even for $\text{gates}+\text{wires}$.)
2. **Unit-cost gate size $\mathrm{size}_G(D)$**: the total number of nodes in $D$ (input nodes, $B_2$ gates, and $A$-oracle gates each contributing $1$), subject to the standard requirement that every $A$-oracle gate has fan-in at most $\mathrm{size}_G(D)$ (so that a size-$s$ circuit cannot issue queries longer than $s$).

For $f : \{0,1\}^n \to \{0,1\}$ and $\mathrm{size} \in \{\mathrm{size}_W, \mathrm{size}_G\}$, define
$$\mathrm{size}^A(f) := \min\big\{\mathrm{size}(D) : D \text{ is an } A\text{-oracle circuit with } D^A(x) = f(x)\ \forall x \in \{0,1\}^n\big\}.$$
For an explicit $A$-oracle circuit $C$, write $\mathrm{size}^A(C) := \mathrm{size}^A(C^A)$ for the minimum size of an $A$-oracle circuit computing the same Boolean function as $C^A$.

### 2.2. Explicit Binary Circuit Encoding

To avoid any ambiguity about input lengths $L_{\text{in}}$, we fix a concrete standard binary encoding $\langle C \rangle \in \{0,1\}^*$ of an $A$-oracle circuit $C$ on $n$ inputs with $V \ge n$ nodes numbered $0, 1, \dots, V-1$ (nodes $0, \dots, n-1$ being $x_1, \dots, x_n$, and node $V-1$ or a designated index $\mathrm{out} \in \{0, \dots, V-1\}$ being the output):
- Let $b_V := \lceil \log_2 \max(V, 2) \rceil$.
- Header: prefix-free encodings of $n - 1$, $V - 1$, and $\mathrm{out}$ (each lying in $\{0, \dots, 2^{b_V} - 1\}$ and thus represented in at most $b_V$ bits), using at most $6 b_V + 6$ bits.
- For each gate $g \in \{n, \dots, V-1\}$: a $5$-bit gate-type tag ($17 \le 2^5$ types: $B_2 \cup \{\mathrm{ORACLE}\}$), a $b_V$-bit fan-in field $\ell(g)$ (when $\ell(g) < V$, or $\lceil \log_2(\ell_{\max}+1) \rceil$ bits in general), followed by $\ell(g)$ source-node indices of $b_V$ bits each.

For any pair of binary strings $(u, v)$, use the standard pairing encoding $\langle u, v \rangle := \mathrm{dbl}(u)\,\mathtt{01}\,v$ where $\mathrm{dbl}$ doubles every bit of $u$, so $|\langle u, v \rangle| = 2|u| + |v| + 2 \le 2(|u|+|v|) + 2$.

### 2.3. Relativized $\mathsf{BPP}^{\mathsf{NP}}$ and $\mathsf{ZPP}^{\mathsf{NP}}$ Machines (Worst-Case and Expected Time)

Fix the canonical $\mathsf{NP}^A$-complete language
$$K^A := \big\{\langle N, y, 1^t \rangle : \text{nondeterministic oracle TM } N^A \text{ accepts } y \text{ within } t \text{ steps}\big\},$$
and analogously $K^{A,f}$ when an additional Boolean function oracle $f : \{0,1\}^n \to \{0,1\}$ is provided. Let $M$ be any probabilistic oracle machine with adaptive access to an arbitrary $\mathsf{NP}^A$ oracle $L \in \mathsf{NTIME}^A(m^{c_L})$ (plus direct queries to $A$, and to $f$ in the black-box setting) running in **worst-case OR expected** polynomial time $\le L_{\mathrm{in}}^{d_1}$ on inputs of length $L_{\mathrm{in}}$ (relative to the limit oracle $A$). We reduce $M$ to a **worst-case** polynomial-time machine $M'$ querying $K^A$ (resp. $K^{A,f}$) directly, always applying syntactic time truncation **before** $K^A$-query padding so that step counts stay strictly worst-case bounded on *every* oracle (avoiding any $\mathbb{E}[T^{c_L+1}]$ moment blowup):

1. **Worst-case $\mathsf{BPP}^{\mathsf{NP}}$ / $\mathsf{ZPP}^{\mathsf{NP}}$ machines:** No truncation is needed (for zero-error $\mathsf{ZPP}^{\mathsf{NP}}$ decision machines outputting $\{0, 1, \bot\}$ with $\Pr[\bot] \le 1/2$, first replace $\bot$ with a uniform random bit, achieving completeness $\ge 3/4 > 2/3$ and soundness $\le 1/4 < 1/3$). Let $M_{\mathrm{trunc}}$ be this worst-case $L_{\mathrm{in}}^{d_1}$-time machine.
2. **Expected-time $\mathsf{BPP}^{\mathsf{NP}}$ / $\mathsf{ZPP}^{\mathsf{NP}}$ search or learning machines (Theorem 1, Items 1–2):** Syntactically truncate $M$ after $20 L_{\mathrm{in}}^{d_1}$ steps (aborting and outputting $\bot$) to obtain a machine $M_{\mathrm{trunc}}$ running in worst-case time $\le 20 L_{\mathrm{in}}^{d_1}$ on *every* oracle. On any input $I$ where $\mathbb{E}_z[\mathrm{time}(M_z^A(I))] \le L_{\mathrm{in}}^{d_1}$ relative to the final oracle $A$, Markov's inequality gives $\Pr_z[\mathrm{time}(M_z^A(I)) > 20 L_{\mathrm{in}}^{d_1}] \le 1/20$, hence
   $$\Pr_z[M_z^A(I) \text{ succeeds}] \le \Pr_z[M_{\mathrm{trunc}, z}^A(I) \text{ succeeds}] + \frac{1}{20}.$$
   Therefore, proving $\Pr_z[M_{\mathrm{trunc}, z}^A(I) \text{ succeeds}] < \frac{1}{400}$ forces $\Pr_z[M_z^A(I) \text{ succeeds}] < \frac{1}{400} + \frac{1}{20} = \frac{21}{400} < \frac{1}{10}$.
3. **Expected-time $\mathsf{BPP}^{\mathsf{NP}}$ / $\mathsf{ZPP}^{\mathsf{NP}}$ gap-decision machines (Theorem 1, Item 3):** First replace $\bot$ by a uniform random bit if $M$ is zero-error $\mathsf{ZPP}$ (preserving expected time $\le L_{\mathrm{in}}^{d_1}$ and giving completeness $\ge 3/4 \ge 2/3$ and soundness $\le 1/4 \le 1/3$). Let $M^{(3)}$ run $3$ independent executions of $M$ and output their majority (expected time $\le 3 L_{\mathrm{in}}^{d_1}$ on $A$; if $\Pr[M^A(I) = 1] \ge 2/3$ then $\Pr[M^{(3), A}(I) = 1] \ge 3(2/3)^2(1/3) + (2/3)^3 = 20/27$, and if $\Pr[M^A(I) = 1] \le 1/3$ then $\Pr[M^{(3), A}(I) = 1] \le 3(1/3)^2(2/3) + (1/3)^3 = 7/27$). Now syntactically truncate $M^{(3)}$ after $100 L_{\mathrm{in}}^{d_1}$ steps (aborting and outputting $0$) to obtain a machine $M_{\mathrm{trunc}}$ running in worst-case time $\le 100 L_{\mathrm{in}}^{d_1}$ on *every* oracle. On any input $I$ where $\mathbb{E}_z[\mathrm{time}(M_z^A(I))] \le L_{\mathrm{in}}^{d_1}$ relative to $A$, Markov's inequality gives $\Pr[\text{abort}] \le 3/100$, so:
   - if $\Pr[M^A(I) = 1] \ge 2/3$, then $\Pr[M_{\mathrm{trunc}}^A(I) = 1] \ge \frac{20}{27} - \frac{3}{100} = \frac{1919}{2700} > \frac{2}{3}$;
   - if $\Pr[M^A(I) = 1] \le 1/3$, then $\Pr[M_{\mathrm{trunc}}^A(I) = 1] \le \frac{7}{27} < \frac{1}{3}$ (and even without fixing aborts to $0$, $\le \frac{7}{27} + \frac{3}{100} = \frac{781}{2700} < \frac{1}{3}$).
   Hence defeating $M_{\mathrm{trunc}}$ with the $(2/3, 1/3)$ threshold immediately defeats $M$ with the same $(2/3, 1/3)$ threshold.

**Query padding (applied *after* syntactic truncation):** Since $M_{\mathrm{trunc}}$ runs in worst-case time at most $100 L_{\mathrm{in}}^{d_1}$ on every oracle, every $L$-query $y$ it submits has length $|y| \le 100 L_{\mathrm{in}}^{d_1}$, so rewriting $y$ into the padded $K^A$ (or $K^{A,f}$) query $\langle N_L, y, 1^{|y|^{c_L}} \rangle$ takes $O(L_{\mathrm{in}}^{d_1 c_L})$ steps to construct and verify. Setting $d := d_1 + d_1 c_L + 2$ (absorbing all constant factors for all sufficiently large $L_{\mathrm{in}}$), the resulting machine $M'$ runs in **worst-case** total time at most $L_{\mathrm{in}}^d$ on *every* oracle, makes at most $L_{\mathrm{in}}^d$ adaptive queries in total (direct $A$-queries, direct $f$-queries, and $K^A$/$K^{A,f}$-queries), reads at most $L_{\mathrm{in}}^d$ random coins, and submits only $K^A$/$K^{A,f}$-queries with time bound $t \le L_{\mathrm{in}}^d$. Thus defeating all worst-case $L_{\mathrm{in}}^d$-time machines $M'$ with threshold $1/400$ (Items 1–2) and $(2/3, 1/3)$ (Item 3) simultaneously defeats all worst-case and expected-polynomial-time $\mathsf{BPP}^{\mathsf{NP}}$ and $\mathsf{ZPP}^{\mathsf{NP}}$ machines.

---

## 3. Main Theorem Statement

**Theorem 1 (Relativization Barrier for Beating $O(n/\log n)$ Circuit Minimization).**
*There exists an oracle $A \subseteq \{0,1\}^*$ such that, under both size conventions $\mathrm{size}^A \in \{\mathrm{size}_W^A, \mathrm{size}_G^A\}$, for every polynomial-time probabilistic oracle machine $M$ with adaptive access to $\mathsf{NP}^A$ (or $\mathsf{NP}^{A,f}$ in item 1, whether worst-case or expected polynomial time) and every function $\alpha : \mathbb{N} \to \mathbb{R}_{>0}$ with $\alpha(n) = o(n/\log n)$:*

1. *(Black-box learning)* $M$ fails to black-box learn $A$-oracle circuits with approximation ratio $\alpha(n)$: for infinitely many $n \in \mathbb{N}$, there exists a Boolean function $f_n : \{0,1\}^n \to \{0,1\}$ with $s^*(n) := \mathrm{size}^A(f_n) \le s_{\mathrm{YES}}(n)$ (where $s_{\mathrm{YES}}(n) = 5n+1$ for $\mathrm{size}_G^A$ and $s_{\mathrm{YES}}(n) = 9n^2$ for $\mathrm{size}_W^A$) such that for **every** $s \in \{1, 2, \dots, s_{\mathrm{YES}}(n)\}$ (in particular for both $s = s^*(n)$ and $s = s_{\mathrm{YES}}(n)$),
   $$\Pr_z\Big[M_z^{A, f_n}(\langle 0^n, 0^s \rangle) \text{ outputs an } A\text{-circuit } D \text{ computing } f_n \text{ with } \mathrm{size}(D) \le \alpha(n)\cdot s_{\mathrm{YES}}(n)\Big] < \frac{1}{10}.$$
2. *(Search circuit minimization)* For infinitely many $n \in \mathbb{N}$, there exists an explicit $A$-oracle circuit $C_n$ on $n$ inputs of encoding length $\le n^4$ with $\mathrm{size}^A(C_n) \le s_{\mathrm{YES}}(n)$ such that on input $C_n$ alone, and likewise on input $\langle C_n, 0^s \rangle$ for every $s \in \{1, \dots, s_{\mathrm{YES}}(n)\}$,
   $$\Pr_z\Big[M_z^A(\text{input}) \text{ outputs an } A\text{-circuit } D \text{ equivalent to } C_n \text{ with } \mathrm{size}(D) \le \alpha(n)\cdot s_{\mathrm{YES}}(n)\Big] < \frac{1}{10}.$$
3. *(Gap-decision circuit minimization)* For infinitely many $n \in \mathbb{N}$, there exists an explicit $A$-oracle circuit $C_n$ on $n$ inputs of encoding length $\le n^4$ such that either
   - $\mathrm{size}^A(C_n) \le s_{\mathrm{YES}}(n)$ yet $\Pr_z[M_z^A(\langle C_n, 0^{s_{\mathrm{YES}}(n)} \rangle) = 1] < 2/3$, or
   - $\mathrm{size}^A(C_n) > \alpha(n)\cdot s_{\mathrm{YES}}(n)$ yet $\Pr_z[M_z^A(\langle C_n, 0^{s_{\mathrm{YES}}(n)} \rangle) = 1] > 1/3$.

*Remark.* Because $\mathrm{size}^A(f_n) \le s_{\mathrm{YES}}(n)$, the stronger inequality $\mathrm{size}(D) \le \alpha(n)\cdot \mathrm{size}^A(f_n)$ implies $\mathrm{size}(D) \le \alpha(n)\cdot s_{\mathrm{YES}}(n)$, so items 1 and 2 also rule out outputting any circuit of size $\le \alpha(n)\cdot \mathrm{size}^A(f_n)$.

---

## 4. Single-Stage Oracle Distribution & Core Lemmas

Fix a stage input length $n \ge 256$, an integer parameter $d \ge 1$, and any already-fixed finite prefix oracle $A_{\mathrm{prev}}$ supported exclusively on query strings of length $\le n - 1$. Define the stage parameters:
- $c := 8d + 5$ (an integer depending *only* on $d$),
- $s_0 := 2n$, $m := 2n$, $p := n^{-c} \in (0, 1/2]$,
- $q := \left\lfloor \dfrac{n}{4 c \lceil \log_2 n \rceil} \right\rfloor$, assuming $n$ is large enough that $q \ge 2$,
- $K := q + 1$.

Let $b_s := \lceil \log_2 s_0 \rceil = \lceil \log_2 n \rceil + 1$ and $b_K := \lceil \log_2 K \rceil$. For every $n \ge 256$ with $q \ge 2$, since $c \ge 13$ and $\lceil \log_2 n \rceil \ge 8$, we have $4c \lceil \log_2 n \rceil \ge 416$, so $q \le \lfloor n / 416 \rfloor$ and $K = q + 1 \le n / 200 < n$ (indeed $q \ge 2$ forces $n \ge 8 \cdot 13 \cdot 8 = 832$, so $1 < n / 800$ and $K = q+1 < n/416 + n/800 < n/200$). Define the two stage query lengths:
$$L^B := 1 + b_s + b_K + n, \qquad L^T := 1 + b_s + 2n + n = 3n + b_s + 1.$$
Since $b_s \le \lceil \log_2 n \rceil + 1$ and $b_K \le \lceil \log_2 n \rceil$, for all $n \ge 256$:
$$n < L^B \le n + 2\lceil \log_2 n \rceil + 2 < 2n < 3n < L^T \le 3n + \lceil \log_2 n \rceil + 2 < 4n.$$
In particular, $L^B \neq L^T$ and both lie strictly inside $(n, 4n)$.

### 4.1. The Coupled Oracle Space $\Omega$

Define a probability space $\Omega$ consisting of three mutually independent random objects:
1. $B \sim \mathrm{Unif}\big(\{0,1\}^{s_0 \times K \times 2^n}\big)$, indexed by $(i, j, x) \in \{0,\dots,s_0-1\} \times \{0,\dots,K-1\} \times \{0,1\}^n$.
   For each block $i \in \{0, \dots, s_0 - 1\}$ and $x \in \{0,1\}^n$, set
   $$h_i(x) := \bigoplus_{j=0}^{K-1} B(i, j, x), \qquad f(x) := \bigoplus_{i=0}^{s_0-1} h_i(x).$$
2. Secret rows $r^* = (r_0^*, \dots, r_{s_0-1}^*) \sim \mathrm{Unif}\big((\{0,1\}^{2n})^{s_0}\big)$.
3. Independent noise bits $E(i, r, x) \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(p)$ for $(i, r, x) \in \{0,\dots,s_0-1\} \times \{0,1\}^{2n} \times \{0,1\}^n$.

From $\omega = (B, r^*, E) \in \Omega$, define two coupled oracles $A_{\mathrm{NO}}(\omega)$ and $A_{\mathrm{YES}}(\omega)$ extending $A_{\mathrm{prev}}$:
- On strings of length $< n$: both agree with $A_{\mathrm{prev}}$.
- On strings of length $L^B$ of the form $\mathtt{0}\,\|\,\mathrm{bin}_{b_s}(i)\,\|\,\mathrm{bin}_{b_K}(j)\,\|\,x$ with $i < s_0$ and $j < K$: both return $B(i, j, x)$.
- On strings of length $L^T$ of the form $\mathtt{1}\,\|\,\mathrm{bin}_{b_s}(i)\,\|\,r\,\|\,x$ with $i < s_0$ and $r \in \{0,1\}^{2n}$:
  - $A_{\mathrm{NO}}$ returns $T_{\mathrm{NO}}(i, r, x) := h_i(x) \oplus E(i, r, x)$;
  - $A_{\mathrm{YES}}$ returns $T_{\mathrm{YES}}(i, r, x) := h_i(x)$ if $r = r_i^*$, and $T_{\mathrm{NO}}(i, r, x) = h_i(x) \oplus E(i, r, x)$ if $r \neq r_i^*$.
- On all other strings (including invalid prefixes/indices and all lengths $\ge 4n$): both return $0$.

### 4.2. The Fixed Explicit Circuit $C_{\mathrm{big}}$ and Small Witness Circuit $C_{\mathrm{small}}$

- **Explicit input circuit $C_{\mathrm{big}}$:** Independent of $\omega \in \Omega$, $C_{\mathrm{big}}$ computes
  $$C_{\mathrm{big}}^A(x) = \bigoplus_{i=0}^{s_0-1} \bigoplus_{j=0}^{K-1} B(i, j, x)$$
  using $n$ input nodes, $2$ constant nodes ($0$ and $1$, to hardwire the fixed prefix/index bits of each query), $s_0 K = 2n K$ oracle gates of fan-in $L^B$, and $s_0 K - 1$ binary XOR gates. Clearly $C_{\mathrm{big}}^{A_{\mathrm{NO}}}(x) = C_{\mathrm{big}}^{A_{\mathrm{YES}}}(x) = f(x)$ for all $x \in \{0,1\}^n$.
  *Exact encoding length bound:* The node count of $C_{\mathrm{big}}$ is $V_{\mathrm{big}} = n + 2 + 2 s_0 K - 1 = n + 4nK + 1$. Using $K = q+1 \ge 3$ and $K \le n/200$ (with $n \ge 832$, $\lceil \log_2 n \rceil \ge 10$), every gate has fan-in $\ell(g) \le L^B < 2n < 13n + 1 \le V_{\mathrm{big}}$ (so $\ell(g)$ fits in $b_{V_{\mathrm{big}}}$ bits), and $V_{\mathrm{big}} \le n^2 / 50 + n + 1 \le n^2$, so $b_{V_{\mathrm{big}}} \le 2\lceil \log_2 n \rceil$. Total incoming wires in $C_{\mathrm{big}}$ are $s_0 K \cdot L^B + 2(s_0 K - 1) \le 4n^2 K + 4nK \le \frac{n^3}{50} + \frac{n^2}{50}$. Hence its binary encoding satisfies
  $$|\langle C_{\mathrm{big}} \rangle| \le (6 b_{V_{\mathrm{big}}} + 6) + V_{\mathrm{big}}(5 + b_{V_{\mathrm{big}}}) + \Big(\tfrac{n^3}{50} + \tfrac{n^2}{50}\Big) b_{V_{\mathrm{big}}} \le \Big(\tfrac{1}{25} + \tfrac{4}{n} + \tfrac{18}{n^3}\Big) n^3 \lceil \log_2 n \rceil \le n^3 \lceil \log_2 n \rceil.$$
  For any $s \le s_{\mathrm{YES}} \le 9n^2$, the paired input $\langle C_{\mathrm{big}}, 0^s \rangle$ has bit-length
  $$L_{\mathrm{in}} \le 2\big(n^3 \lceil \log_2 n \rceil + 9n^2\big) + 2 \le 3 n^3 \lceil \log_2 n \rceil < n^4$$
  (since $3 \lceil \log_2 n \rceil \le 30 < 832 \le n$ for all $n \ge 832$; indeed $3 \lceil \log_2 n \rceil < n$ for all $n \ge 16$, and $18n^2 + 2 \le n^3 \lceil \log_2 n \rceil$ for all $n \ge 3$). Likewise, $|\langle 0^n, 0^s \rangle| \le 2(n + 9n^2) + 2 < n^4$.

- **Small YES-world circuit $C_{\mathrm{small}}$:** Given $r^* = (r_0^*, \dots, r_{s_0-1}^*)$, define $C_{\mathrm{small}}$ to compute
  $$C_{\mathrm{small}}^{A_{\mathrm{YES}}}(x) = \bigoplus_{i=0}^{s_0-1} T_{\mathrm{YES}}(i, r_i^*, x) = \bigoplus_{i=0}^{s_0-1} h_i(x) = f(x)$$
  using $n$ input nodes, $2$ constant nodes ($0$ and $1$), $s_0 = 2n$ oracle gates each of fan-in $L^T < 4n$, and $s_0 - 1 = 2n - 1$ binary XOR gates.
  - **Unit-cost gate size:** $\mathrm{size}_G(C_{\mathrm{small}}) = n + 2 + 2n + (2n - 1) = 5n + 1$, and every oracle gate has fan-in $L^T < 4n < 5n + 1$. Thus $\mathrm{size}_G^{A_{\mathrm{YES}}}(f) \le s_{\mathrm{YES}, G} := 5n + 1$.
  - **Fan-in / wire size:** $\mathrm{size}_W(C_{\mathrm{small}}) = n + 2 + 2n L^T + (2n - 1) = 2n L^T + 3n + 1 < 8n^2 + 3n + 1 < 9n^2$ (indeed even total gates plus total incoming wires is $2n L^T + 9n - 1 < 9n^2$ for all $n \ge 10$). Thus $\mathrm{size}_W^{A_{\mathrm{YES}}}(f) \le s_{\mathrm{YES}, W} := 9n^2$.

---

### 4.3. Lemma 1 (Two-Sided Coupling Lemma for Adaptive $\mathsf{P}^{\mathsf{NP}}$ Machines)

**Lemma 1.** *Let $M$ be any deterministic oracle machine making at most $T$ adaptive queries in total, where each query is either (i) a direct query to $A$, (ii) a direct query to $f = C_{\mathrm{big}}^A$, or (iii) a query $\langle N, y, 1^t \rangle$ to $K^{A, f}$ with $t \le T$ (so every computation path of $N^{A,f}(y)$ makes at most $T$ queries to $A$ and arbitrarily many queries to $f$). Let $\mathcal{E}_{\mathrm{coup}} \subseteq \Omega$ be the event that $M^{A_{\mathrm{NO}}, f}$ and $M^{A_{\mathrm{YES}}, f}$ have different query-answer transcripts. Then*
$$\Pr_{\Omega}[\mathcal{E}_{\mathrm{coup}}] \le \frac{T^2}{2^{2n}} + T^2 p.$$

*Proof.* View a direct query $A(w)$ as the 1-path nondeterministic query "accept iff $A(w)=1$" (making 1 query to $A$), and note that direct queries to $f = C_{\mathrm{big}}^A$ return identical bits under $A_{\mathrm{NO}}$ and $A_{\mathrm{YES}}$ because $B$ is identical in both oracles.

For any $\omega = (B, r^*, E) \in \Omega$:
- Run $M$ on $(A_{\mathrm{NO}}(\omega), f)$ to obtain its sequence of queries $Q_1^{\mathrm{NO}}, \dots, Q_k^{\mathrm{NO}}$ ($k \le T$) and answers $b_1, \dots, b_k \in \{0,1\}$. For each $t \le k$ with $b_t = 1$, let $w_t^{\mathrm{NO}}$ be the lexicographically first accepting computation path of $Q_t^{\mathrm{NO}}$ on $(A_{\mathrm{NO}}(\omega), f)$. Define
  $$R_{\mathrm{NO}}(A_{\mathrm{NO}}) := \bigcup_{\substack{1 \le t \le k \\ b_t = 1}} \big\{(i, r) \in \{0,\dots,s_0-1\} \times \{0,1\}^{2n} : w_t^{\mathrm{NO}} \text{ queries } T(i, r, x) \text{ for some } x\big\}.$$
  Because $k \le T$ and each $w_t^{\mathrm{NO}}$ makes at most $T$ queries to $A$, we always have $|R_{\mathrm{NO}}(A_{\mathrm{NO}})| \le T^2$.
- Run $M$ on $(A_{\mathrm{YES}}(\omega), f)$ to obtain its queries $Q_1^{\mathrm{YES}}, \dots, Q_{k'}^{\mathrm{YES}}$ ($k' \le T$) and answers $a_1, \dots, a_{k'} \in \{0,1\}$. For each $t \le k'$ with $a_t = 1$, let $w_t^{\mathrm{YES}}$ be the lexicographically first accepting path of $Q_t^{\mathrm{YES}}$ on $(A_{\mathrm{YES}}(\omega), f)$. Define
  $$X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*) := \bigcup_{\substack{1 \le t \le k' \\ a_t = 1}} \big\{(i, x) \in \{0,\dots,s_0-1\} \times \{0,1\}^n : w_t^{\mathrm{YES}} \text{ queries } T(i, r_i^*, x)\big\}.$$
  Again, $|X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*)| \le T^2$ always.

Now suppose $\omega \in \mathcal{E}_{\mathrm{coup}}$, and let $t^* \in \{1, \dots, T\}$ be the *smallest* index where the $t^*$-th oracle query receives different answers in the two runs. Since all prior queries $1, \dots, t^*-1$ received identical answers, $M$ is in the identical state before step $t^*$, so $Q_{t^*}^{\mathrm{NO}} = Q_{t^*}^{\mathrm{YES}} =: Q_{t^*}$ and $b_{t^*} \neq a_{t^*}$. There are two exhaustive cases:

- **Case A ($b_{t^*} = 1$ and $a_{t^*} = 0$):** Since $Q_{t^*}$ rejects on $(A_{\mathrm{YES}}, f)$, the path $w_{t^*}^{\mathrm{NO}}$ cannot accept on $(A_{\mathrm{YES}}, f)$. Because $f$ and all entries of $A$ outside $\{(i, r_i^*, x)\}$ coincide in $A_{\mathrm{NO}}$ and $A_{\mathrm{YES}}$, $w_{t^*}^{\mathrm{NO}}$ must query $T(i, r_i^*, x)$ for some $i, x$. Hence $(i, r_i^*) \in R_{\mathrm{NO}}(A_{\mathrm{NO}})$ for some $i$.
  Crucially, $A_{\mathrm{NO}}$ is a deterministic function of $(B, E)$, which is **completely independent** of $r^* = (r_0^*, \dots, r_{s_0-1}^*) \sim \mathrm{Unif}((\{0,1\}^{2n})^{s_0})$. Conditioned on $(B, E)$, each of the at most $T^2$ pairs $(i, r) \in R_{\mathrm{NO}}(A_{\mathrm{NO}})$ satisfies $\Pr_{r^*}[r_i^* = r] = 2^{-2n}$. By the union bound and law of total probability,
  $$\Pr_{\Omega}[\text{Case A}] \le \mathbb{E}_{B, E}\!\left[\frac{|R_{\mathrm{NO}}(A_{\mathrm{NO}})|}{2^{2n}}\right] \le \frac{T^2}{2^{2n}}.$$

- **Case B ($b_{t^*} = 0$ and $a_{t^*} = 1$):** Since $Q_{t^*}$ rejects on $(A_{\mathrm{NO}}, f)$, the path $w_{t^*}^{\mathrm{YES}}$ cannot accept on $(A_{\mathrm{NO}}, f)$. Because $A_{\mathrm{YES}}$ and $A_{\mathrm{NO}}$ differ *only* at queries $T(i, r_i^*, x)$ where $E(i, r_i^*, x) = 1$, there must exist $(i, x) \in X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*)$ with $E(i, r_i^*, x) = 1$.
  Let $E_{\mathrm{other}} := \{E(i, r, x) : r \neq r_i^*\}$. Crucially, $(A_{\mathrm{YES}}, r^*)$ is a deterministic function of $(B, r^*, E_{\mathrm{other}})$, so $X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*)$ is fixed once $(B, r^*, E_{\mathrm{other}})$ is fixed. Meanwhile, conditioned on $(B, r^*, E_{\mathrm{other}})$, the secret-row noise bits $\{E(i, r_i^*, x)\}_{i, x}$ remain **i.i.d. $\mathrm{Bernoulli}(p)$**! By the union bound and law of total probability,
  $$\Pr_{\Omega}[\text{Case B}] \le \mathbb{E}_{B, r^*, E_{\mathrm{other}}}\!\Big[\big|X_{\mathrm{YES}}(A_{\mathrm{YES}}, r^*)\big| \cdot p\Big] \le T^2 p.$$

Combining Cases A and B gives $\Pr_{\Omega}[\mathcal{E}_{\mathrm{coup}}] \le \frac{T^2}{2^{2n}} + T^2 p$. $\square$

---

### 4.4. Lemma 2 (NO-World Circuit Size Lower Bound)

We prove that with overwhelming probability over $A_{\mathrm{NO}}$, no small $A_{\mathrm{NO}}$-oracle circuit computes $f$. We break this into two clean sub-lemmas: a single-column adaptive decision-tree bound (Lemma 2a) and a multi-column stopping-set decoupling bound (Lemma 2b).

#### Lemma 2a (Adaptive Parity-of-Noisy-Blocks Error Lower Bound)

**Lemma 2a.** *Fix integers $s_0 \ge 1$, $K \ge 2$, $q \in \{1, \dots, K - 1\}$, $m \ge 1$, and $p \in (0, 1/2]$. Consider a single column consisting of $s_0$ independent blocks $i \in \{0, \dots, s_0 - 1\}$, where $B_i(0), \dots, B_i(K-1) \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\{0,1\})$, $h_i := \bigoplus_{j=0}^{K-1} B_i(j)$, and $T_i(r) := h_i \oplus E_i(r)$ for $r \in \{0,1\}^m$ with $E_i(r) \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(p)$ mutually independent of $B$. Then for **every** deterministic adaptive decision tree $\mathcal{T}$ of depth at most $s_0 q - 1$ querying bits of $(B, T)$ and outputting a bit $\mathcal{T}(B, T) \in \{0,1\}$,*
$$\Pr_{B, E}\!\left[\mathcal{T}(B, T) \neq \bigoplus_{i=0}^{s_0-1} h_i\right] \ge \frac{p^{q-1}}{2}.$$

*Proof.* Without loss of generality, no root-to-leaf path of $\mathcal{T}$ queries the same oracle entry twice (duplicate queries can be short-circuited without increasing depth). Let $\mathcal{L}$ be the set of leaves of $\mathcal{T}$ reached with nonzero probability. For each leaf $\ell \in \mathcal{L}$, let $\mathcal{T}(\ell) \in \{0,1\}$ be its output label, and for each $i \in \{0, \dots, s_0-1\}$ let $b_i(\ell)$ and $t_i(\ell)$ be the numbers of queries made along the root-to-$\ell$ path to $B_i$ and $T_i$, respectively, with $q_i(\ell) := b_i(\ell) + t_i(\ell)$.

Because the depth of $\mathcal{T}$ is at most $s_0 q - 1$, we have $\sum_{i=0}^{s_0-1} q_i(\ell) \le s_0 q - 1$. By the pigeonhole principle, there exists a block index $i^* = i^*(\ell) \in \{0, \dots, s_0 - 1\}$ (depending solely on the leaf $\ell$) such that
$$b_{i^*}(\ell) + t_{i^*}(\ell) = q_{i^*}(\ell) \le q - 1 < K.$$

Let $\Omega_{\mathrm{col}}$ denote the single-column sample space, factoring as $\Omega_{\mathrm{col}} = \prod_{i=0}^{s_0-1} \Omega_i$ across independent blocks. Because $\mathcal{T}$ is deterministic, the event $\{\text{reach }\ell\}$ is the exact intersection $\bigcap_{i=0}^{s_0-1} F_i(\ell)$, where $F_i(\ell) \subseteq \Omega_i$ is the event that the $b_i(\ell)$ queried entries of $B_i$ and $t_i(\ell)$ queried entries of $T_i$ match the branch labels along $\ell$.

Fix $\ell \in \mathcal{L}$ and abbreviate $i^* := i^*(\ell)$, $b := b_{i^*}(\ell)$, $t := t_{i^*}(\ell)$. Let $w \in \{0, \dots, t\}$ be the number of queried $T_{i^*}$ entries labeled $1$ along $\ell$. We compute the exact conditional distribution of $h_{i^*}$ given $F_{i^*}(\ell)$:
1. Since $b \le q - 1 < K$, there exists at least one index $j_0 \in \{0, \dots, K-1\}$ not queried along $\ell$. Flipping the bit $B_{i^*}(j_0)$ is a measure-preserving involution on the uniform distribution of $B_{i^*}$ that leaves all $b$ queried entries of $B_{i^*}$ unchanged while flipping $h_{i^*} = \bigoplus_{j=0}^{K-1} B_{i^*}(j)$. Therefore, conditioned on the $b$ queried bits of $B_{i^*}$, we have $\Pr[h_{i^*} = 0] = \Pr[h_{i^*} = 1] = 1/2$.
2. Conditioned on $h_{i^*}$ and the $b$ queried bits of $B_{i^*}$, the $t$ distinct queried entries of $T_{i^*}$ are mutually independent, with likelihood
   $$L_0 := p^w (1-p)^{t-w} \quad \text{if } h_{i^*} = 0, \qquad L_1 := (1-p)^w p^{t-w} \quad \text{if } h_{i^*} = 1.$$
3. By Bayes' rule, for either bit $c \in \{0,1\}$,
   $$\Pr\big[h_{i^*} \neq c \mid F_{i^*}(\ell)\big] \ge \frac{\min(L_0, L_1)}{L_0 + L_1} = \frac{p^{\max(w, t-w)} (1-p)^{\min(w, t-w)}}{p^w (1-p)^{t-w} + (1-p)^w p^{t-w}} = \frac{1}{1 + \left(\frac{1-p}{p}\right)^{|2w - t|}}.$$
   Since $p \in (0, 1/2]$ gives $(1-p)/p \ge 1$ and $|2w - t| \le t \le q - 1$,
   $$\frac{1}{1 + \left(\frac{1-p}{p}\right)^{|2w - t|}} \ge \frac{1}{1 + \left(\frac{1-p}{p}\right)^{q-1}} = \frac{p^{q-1}}{p^{q-1} + (1-p)^{q-1}} \ge \frac{p^{q-1}}{2}$$
   (since $p^{q-1} \le 1$ and $(1-p)^{q-1} \le 1$, so $p^{q-1} + (1-p)^{q-1} \le 2$; for $q \ge 2$ one even has $p^{q-1} + (1-p)^{q-1} \le p + (1-p) = 1$).

Finally, fix any realization $\omega_{-i^*}$ of the blocks $i \neq i^*$ belonging to $\bigcap_{i \neq i^*} F_i(\ell)$. This fixes $c(\ell, \omega_{-i^*}) := \mathcal{T}(\ell) \oplus \bigoplus_{i \neq i^*} h_i \in \{0,1\}$, and $\mathcal{T}(\ell) \neq \bigoplus_{i=0}^{s_0-1} h_i$ holds iff $h_{i^*} \neq c(\ell, \omega_{-i^*})$. By independence of block $i^*$ from all blocks $i \neq i^*$,
$$\Pr\Big[\mathcal{T}(B, T) \neq \bigoplus_{i=0}^{s_0-1} h_i \;\Big|\; \text{reach }\ell,\ \omega_{-i^*}\Big] = \Pr\big[h_{i^*} \neq c(\ell, \omega_{-i^*}) \mid F_{i^*}(\ell)\big] \ge \frac{p^{q-1}}{2}.$$
Averaging over all $\ell \in \mathcal{L}$ and all $\omega_{-i^*} \in \bigcap_{i \neq i^*} F_i(\ell)$ yields $\Pr_{B, E}[\mathcal{T}(B, T) \neq \bigoplus_{i=0}^{s_0-1} h_i] \ge \frac{p^{q-1}}{2}$. $\square$

---

#### Lemma 2b (Multi-Column Stopping-Set Bound & Union Bound over Circuits)

**Lemma 2b.** *In the stage-$u$ setup above (with $n \ge 832$, $c = 8d+5$, $s_0 = 2n$, $q = \lfloor \frac{n}{4c \lceil \log_2 n \rceil} \rfloor \ge 2$, $K = q+1$, $p = n^{-c}$), suppose $n$ also satisfies*
$$2^{\lceil 3n/4 \rceil} \ge 8 n^2 \big(20 n^4 \lceil \log_2 n \rceil + 11\big). \tag{$\star$}$$
*Let $\mathcal{E}_{\mathrm{ckt}} \subseteq \Omega$ be the event that there exists an $A_{\mathrm{NO}}$-oracle circuit $D$ on $n$ inputs satisfying either $\mathrm{size}_G(D) \le 2nq - 1$ (with every oracle gate having fan-in $\le 2nq - 1$) or $\mathrm{size}_W(D) \le 2n^2 q - 1$, such that $D^{A_{\mathrm{NO}}}(x) = f(x)$ for all $x \in \{0,1\}^n$. Then*
$$\Pr_{\Omega}[\mathcal{E}_{\mathrm{ckt}}] \le \frac{1}{1024}.$$

*Proof.* Let $\mathcal{D}$ be the family of all $A$-oracle circuits $D$ on $n$ inputs satisfying $\mathrm{size}_G(D) \le S_G := 2nq - 1$ (max oracle fan-in $\le S_G$) or $\mathrm{size}_W(D) \le S_W := 2n^2 q - 1$.

**Step 1 (Every $D \in \mathcal{D}$ has at most $S_{\mathrm{or}} := 2nq - 1$ stage-$u$ oracle gates).**
- If $\mathrm{size}_G(D) \le 2nq - 1$, then $D$ has at most $2nq - 1$ nodes in total, hence at most $2nq - 1$ oracle gates.
- If $\mathrm{size}_W(D) \le 2n^2 q - 1$, then every oracle gate of $D$ that can query stage $u$ has fan-in either $L^B > n$ or $L^T > 3n$, so each such oracle gate contributes at least $n + 1$ to $\mathrm{size}_W(D)$. Hence $D$ contains at most $\lfloor (2n^2 q - 1) / (n + 1) \rfloor \le 2nq - 1$ stage-$u$ oracle gates.

Notice that all non-stage-$u$ oracle gates in $D$ query lengths outside $\{L^B, L^T\}$; on $A_{\mathrm{NO}}$, every query outside $\{L^B, L^T\}$ returns either a fixed bit of $A_{\mathrm{prev}}$ (for lengths $< n$) or $0$, completely independent of $(B, E)$. Thus, fixing any input $x \in \{0,1\}^n$ and evaluating $D$ in a fixed topological order yields a deterministic adaptive decision tree $\mathcal{T}_{D, x}$ of depth at most $S_{\mathrm{or}} = s_0 q - 1$ querying stage-$u$ entries of $(B, T_{\mathrm{NO}})$ across columns $y \in \{0,1\}^n$.

**Step 2 (Lazy-revelation stopping-set bound for a fixed $D \in \mathcal{D}$).**
Set $\delta := \frac{1}{2} p^{q-1} = \frac{1}{2 n^{c(q-1)}}$ and $M := \left\lfloor \frac{2^n}{S_{\mathrm{or}} + 1} \right\rfloor$. Define a sequential greedy column-revelation process on $A_{\mathrm{NO}}$:
- Set $\mathcal{R}_0 := \emptyset$ and $\mathcal{U}_0 := \{0,1\}^n$.
- For $t = 1, 2, \dots, M$:
  1. Since $|\mathcal{R}_{t-1}| \le (t-1)(S_{\mathrm{or}} + 1) < M(S_{\mathrm{or}} + 1) \le 2^n$, the set $\mathcal{U}_{t-1} := \{0,1\}^n \setminus \mathcal{R}_{t-1}$ is nonempty. Let $x^{(t)} := \min_{\mathrm{lex}} \mathcal{U}_{t-1}$.
  2. Evaluate $\mathcal{T}_{D, x^{(t)}}$ on $A_{\mathrm{NO}}$, let $Q_t \subseteq \{0,1\}^n$ be the set of columns queried during this evaluation ($|Q_t| \le S_{\mathrm{or}}$), and define the event $G_t := \{D^{A_{\mathrm{NO}}}(x^{(t)}) = f(x^{(t)})\}$.
  3. Update $\mathcal{R}_t := \mathcal{R}_{t-1} \cup \{x^{(t)}\} \cup Q_t$, so $|\mathcal{R}_t| \le |\mathcal{R}_{t-1}| + S_{\mathrm{or}} + 1 \le t(S_{\mathrm{or}} + 1)$.

Let $\mathcal{F}_t$ be the $\sigma$-algebra generated by the random set $\mathcal{R}_t$ and the oracle entries of $A_{\mathrm{NO}}$ in all columns $y \in \mathcal{R}_t$. We claim that for every $t \in \{0, 1, \dots, M\}$, conditioned on any event $\{\mathcal{R}_t = R,\ A_{\mathrm{NO}}|_R = \omega_R\}$ of positive probability, the columns of $A_{\mathrm{NO}}$ outside $R$ retain their exact unconditioned independent product distribution. Indeed, tracing Steps $1, \dots, t$ on $\omega_R$ deterministically determines $x^{(1)}, \dots, x^{(t)}$, the queries $Q_1, \dots, Q_t$ (all contained in $R$), and the final set $\mathcal{R}_t = R$ without reading any bit in $\{0,1\}^n \setminus R$; thus $\{\mathcal{R}_t = R,\ A_{\mathrm{NO}}|_R = \omega_R\}$ depends solely on the coordinates in $R$, which are independent of $\{0,1\}^n \setminus R$.

Now fix $t \in \{1, \dots, M\}$ and condition on any atom $\{\mathcal{R}_{t-1} = R,\ A_{\mathrm{NO}}|_R = \omega_R\}$ of $\mathcal{F}_{t-1}$. This fixes $x^{(t)} = \min_{\mathrm{lex}}(\{0,1\}^n \setminus R)$. Further condition on any realization $\omega_{\mathrm{other}}$ of all columns $y \in \{0,1\}^n \setminus (R \cup \{x^{(t)}\})$. Once $(\omega_R, \omega_{\mathrm{other}})$ is fixed, every query of $\mathcal{T}_{D, x^{(t)}}$ to any column $y \neq x^{(t)}$ evaluates to a fixed constant bit, so $\mathcal{T}_{D, x^{(t)}}$ collapses to a deterministic adaptive decision tree of depth at most $S_{\mathrm{or}} = s_0 q - 1$ querying *only* column $x^{(t)}$. Because column $x^{(t)}$ is independent of all other columns and retains its unconditioned single-column distribution, Lemma 2a yields
$$\Pr\big[G_t \;\big|\; \mathcal{R}_{t-1} = R,\ A_{\mathrm{NO}}|_R = \omega_R,\ \omega_{\mathrm{other}}\big] \le 1 - \delta.$$
Averaging over $\omega_{\mathrm{other}}$ gives $\Pr[G_t \mid \mathcal{F}_{t-1}] \le 1 - \delta$. Moreover, $G_1, \dots, G_{t-1}$ are all $\mathcal{F}_{t-1}$-measurable (since $D^{A_{\mathrm{NO}}}(x^{(j)})$ and $f(x^{(j)})$ depend only on columns in $\mathcal{R}_j \subseteq \mathcal{R}_{t-1}$). By the chain rule,
$$\Pr_{\Omega}\big[\forall x \in \{0,1\}^n,\ D^{A_{\mathrm{NO}}}(x) = f(x)\big] \le \Pr_{\Omega}\!\left[\bigcap_{t=1}^{M} G_t\right] = \prod_{t=1}^{M} \Pr_{\Omega}\big[G_t \mid G_1, \dots, G_{t-1}\big] \le (1 - \delta)^M.$$

**Step 3 (Exact algebraic decay bound for $(1 - \delta)^M$).**
Note that $r := 1/\delta = 2 n^{c(q-1)}$ is a positive integer. Since $(1-\delta)(1+\delta) = 1 - \delta^2 < 1$ and Bernoulli's inequality gives $(1+\delta)^r \ge 1 + r\delta = 2$, we have
$$(1 - \delta)^r < \frac{1}{(1 + \delta)^r} \le \frac{1}{2}, \qquad\text{hence}\qquad (1 - \delta)^M \le (1 - \delta)^{r \lfloor M/r \rfloor} \le 2^{-\lfloor M/r \rfloor}.$$
Because $c q \lceil \log_2 n \rceil \le \lfloor n/4 \rfloor$, we have $c(q-1)\lceil \log_2 n \rceil < \lfloor n/4 \rfloor$, so $n^{c(q-1)} \le (2^{\lceil \log_2 n \rceil})^{c(q-1)} \le 2^{\lfloor n/4 \rfloor}$, giving $r \le 2 \cdot 2^{\lfloor n/4 \rfloor}$. Also $S_{\mathrm{or}} + 1 = 2nq \le 2n^2$ and $2^n / (2n^2) \ge 2$ (for $n \ge 16$), so $M \ge \lfloor 2^n / (2n^2) \rfloor \ge 2^n / (4n^2)$. Using the exact integer identity $n - \lfloor n/4 \rfloor = \lceil 3n/4 \rceil$,
$$\left\lfloor \frac{M}{r} \right\rfloor \ge \frac{M}{r} - 1 \ge \frac{2^n}{8 n^2 \cdot 2^{\lfloor n/4 \rfloor}} - 1 = \frac{2^{\lceil 3n/4 \rceil}}{8 n^2} - 1.$$

**Step 4 (Exact circuit count $|\mathcal{D}|$ and union bound).**
Since $q \le \lfloor n / 416 \rfloor < n$, we have $S_G = 2nq - 1 < 2n^2$ and $S_W = 2n^2 q - 1 < 2n^3$. Every $D \in \mathcal{D}$ (padding the $n$ input nodes into $\{0, \dots, n-1\}$ if needed) has total node count $v \le V := 3n^3$ (since $S_W + n + 2 < 2n^3 + n + 2 \le 3n^3$ and $S_G + n + 2 < 3n^2 \le 3n^3$) and total incoming wires at most $W := 4n^4$ (since $2 S_W < 4n^3 < 4n^4$ and $S_G^2 < 4n^4$). A circuit $D \in \mathcal{D}$ is uniquely specified by:
- its node count $v \in \{n, \dots, V\}$ ($\le V$ choices) and output node $\mathrm{out} \in \{0, \dots, v-1\}$ ($\le V$ choices),
- a gate type from $B_2 \cup \{\mathrm{ORACLE}\}$ for each of the $v - n$ non-input nodes ($\le 17^V$ choices),
- a fan-in tuple $(\ell_n, \dots, \ell_{v-1}) \in \mathbb{Z}_{\ge 0}^{v-n}$ with $\sum \ell_g \le W$ ($\binom{W + v - n}{v - n} \le 2^{W + V}$ choices),
- a source node in $\{0, \dots, v-1\}$ for each of the $\le W$ incoming wire slots ($\le V^W$ choices).

Hence
$$|\mathcal{D}| \le V^2 \cdot 17^V \cdot 2^{W + V} \cdot V^W \le 34^V \cdot (2V)^{W + 2}.$$
For $n \ge 256$, $34 < 2^6$ gives $34^V \le 2^{18 n^3}$, and $2V \le 6n^3 < n^4 \le 2^{4\lceil \log_2 n \rceil}$ gives $(2V)^{W+2} \le 2^{4\lceil \log_2 n \rceil (4n^4 + 2)} = 2^{16 n^4 \lceil \log_2 n \rceil + 8 \lceil \log_2 n \rceil}$. Since $18 n^3 + 8 \lceil \log_2 n \rceil \le 4 n^4 \lceil \log_2 n \rceil$, we obtain
$$|\mathcal{D}| \le 2^{20 n^4 \lceil \log_2 n \rceil}.$$
Combining Steps 2–4 with condition $(\star)$ yields $\lfloor M/r \rfloor \ge 20 n^4 \lceil \log_2 n \rceil + 10$, and therefore
$$\Pr_{\Omega}[\mathcal{E}_{\mathrm{ckt}}] \le |\mathcal{D}| \cdot 2^{-\lfloor M/r \rfloor} \le 2^{20 n^4 \lceil \log_2 n \rceil} \cdot 2^{-20 n^4 \lceil \log_2 n \rceil - 10} = 2^{-10} = \frac{1}{1024}. \quad \square$$

---

## 5. Proof of Theorem 1 (Full Diagonalization Construction)

We now assemble the single oracle $A \subseteq \{0,1\}^*$ in stages $u = 1, 2, 3, \dots$ to defeat every polynomial-time probabilistic oracle machine across all modes, size measures, and infinitely many input lengths.

### 5.1. Enumeration of Diagonalization Requirements

Fix a bijection $u \mapsto (e_u, d_u, \mathrm{mode}_u, \mathrm{meas}_u, \ell_u)$ from $\mathbb{Z}_{\ge 1}$ onto
$$\mathbb{N} \times \mathbb{Z}_{\ge 1} \times \{\mathsf{Learn}, \mathsf{Search}, \mathsf{GapDec}\} \times \{G, W\} \times \mathbb{Z}_{\ge 1},$$
where:
- $e_u$ indexes a probabilistic oracle Turing machine $M_{e_u}$ (with access to $A$ and $K^A$, plus $f$ and $K^{A,f}$ when $\mathrm{mode}_u = \mathsf{Learn}$);
- $d_u \ge 1$ clocks $M_{e_u}$ and every submitted $K^A$/$K^{A,f}$-query to run in at most $L_{\mathrm{in}}^{d_u}$ steps on inputs of length $L_{\mathrm{in}}$ (and reads at most $L_{\mathrm{in}}^{d_u}$ random bits);
- $\mathrm{meas}_u \in \{G, W\}$ selects the size measure $\mathrm{size}_G$ ($s_{\mathrm{YES}} = 5n+1$) or $\mathrm{size}_W$ ($s_{\mathrm{YES}} = 9n^2$);
- $\mathrm{mode}_u$ selects:
  - $\mathsf{Learn}$: black-box learning on inputs $I_{u,s} = \langle 0^n, 0^s \rangle$ for all $s \in \{1, \dots, s_{\mathrm{YES}}\}$;
  - $\mathsf{Search}$: search minimization simultaneously on the bare circuit input $I_{u,0} = \langle C_{\mathrm{big}} \rangle$ and on every paired input $I_{u,s} = \langle C_{\mathrm{big}}, 0^s \rangle$ for $s \in \{1, \dots, s_{\mathrm{YES}}\}$;
  - $\mathsf{GapDec}$: gap-decision minimization on input $I_u = \langle C_{\mathrm{big}}, 0^{s_{\mathrm{YES}}} \rangle$;
- $\ell_u \ge 1$ guarantees that every tuple $(e, d, \mathrm{mode}, \mathrm{meas})$ appears infinitely often.

### 5.2. Stage-$u$ Construction and Non-Interference

Initialize $R_0 := 256$ and $A_0 := \emptyset$. At stage $u \ge 1$, given the finite oracle $A_{u-1}$ supported on strings of length $\le R_{u-1}$, set $c_u := 8 d_u + 5$ and pick an integer $n_u \in \mathbb{N}$ large enough that:
1. $n_u > R_{u-1}$, $n_u \ge 256$, and $n_u \ge 2^{\ell_u}$;
2. $q_u := \left\lfloor \dfrac{n_u}{4 c_u \lceil \log_2 n_u \rceil} \right\rfloor \ge 2$;
3. $2^{2 n_u} \ge 10000 \cdot n_u^2 \cdot \big(n_u^{8 d_u} + 2 n_u^2\big)$;
4. $2^{\lceil 3 n_u / 4 \rceil} \ge 8 n_u^2 \big(20 n_u^4 \lceil \log_2 n_u \rceil + 11\big)$ (condition $(\star)$ of Lemma 2b).

All four conditions hold for all sufficiently large $n_u$ because $n_u / \log_2 n_u$, $2^{2 n_u}$, and $2^{3 n_u / 4}$ grow faster than any fixed polynomial in $n_u$. Set $T_u := n_u^{4 d_u}$ and $R_u := \max(4 n_u, T_u, 2 n_u^3)$.

By Section 4.2, every stage-$u$ input $I$ has bit-length $L_{\mathrm{in}} \le n_u^4$, so the clocked machine $M := M_{e_u}$ runs in time at most $L_{\mathrm{in}}^{d_u} \le n_u^{4 d_u} = T_u \le R_u$, and every circuit in $\mathcal{D}_u$ has max oracle fan-in at most $\max(2 n_u q_u - 1, 2 n_u^2 q_u - 1) < 2 n_u^3 \le R_u$. Because every subsequent stage $v > u$ only modifies $A$ on lengths strictly in $(n_v, 4 n_v)$ with $n_v > R_u$, **the behavior of $M$ on stage-$u$ inputs and the values of $C_{\mathrm{big}}$, $C_{\mathrm{small}}$, and every circuit in $\mathcal{D}_u$ are permanently frozen once stage $u$ is fixed.**

Form the coupled stage-$u$ probability space $\Omega_u$ extending $A_{\mathrm{prev}} := A_{u-1}$ as in Section 4.1. Let $z \in \{0,1\}^{T_u}$ be $M$'s uniform random tape, independent of $\Omega_u$. Set $s_{\mathrm{YES}} := 5 n_u + 1$ if $\mathrm{meas}_u = G$ and $s_{\mathrm{YES}} := 9 n_u^2$ if $\mathrm{meas}_u = W$ (always $s_{\mathrm{YES}} \le 9 n_u^2$).

#### Case 1: $\mathrm{mode}_u \in \{\mathsf{Learn}, \mathsf{Search}\}$

Let $\mathcal{I}_u$ be the finite set of stage-$u$ inputs ($\{I_{u,s} : 1 \le s \le s_{\mathrm{YES}}\}$ for $\mathsf{Learn}$, or $\{I_{u,0}\} \cup \{I_{u,s} : 1 \le s \le s_{\mathrm{YES}}\}$ for $\mathsf{Search}$), so $|\mathcal{I}_u| \le s_{\mathrm{YES}} + 1 \le 9 n_u^2 + 1 < 10 n_u^2$.

For each input $I \in \mathcal{I}_u$:
- Let $\mathcal{E}_{\mathrm{coup}}(I) \subseteq \Omega_u \times \{0,1\}^{T_u}$ be the event that $M_z^{A_{\mathrm{NO}}}$ and $M_z^{A_{\mathrm{YES}}}$ (with oracle $f_u = C_{\mathrm{big}}^A$ in mode $\mathsf{Learn}$) have different query-answer transcripts on input $I$. By Lemma 1 (applied for each fixed $z$, then averaged over $z$),
  $$\Pr_{\Omega_u, z}[\mathcal{E}_{\mathrm{coup}}(I)] \le \frac{T_u^2}{2^{2 n_u}} + T_u^2 p_u = \frac{n_u^{8 d_u}}{2^{2 n_u}} + \frac{1}{n_u^5}.$$
- Let $\mathcal{E}_{\mathrm{hit}}(I) \subseteq \Omega_u \times \{0,1\}^{T_u}$ be the event that $\omega \notin \mathcal{E}_{\mathrm{ckt}}$, the output string $D_{\mathrm{NO}} := M_z^{A_{\mathrm{NO}}}(I)$ encodes a circuit in $\mathcal{D}_u$, and on the lexicographically first input $x_0 = x_0(A_{\mathrm{NO}}, z) \in \{0,1\}^{n_u}$ where $D_{\mathrm{NO}}^{A_{\mathrm{NO}}}(x_0) \neq f_u(x_0)$, the evaluation of $D_{\mathrm{NO}}^{A_{\mathrm{NO}}}(x_0)$ queries $T_u(i, r_i^*, x')$ for some $i \in \{0, \dots, s_0 - 1\}$ and $x' \in \{0,1\}^{n_u}$. Because $(D_{\mathrm{NO}}, x_0)$ is a deterministic function of $(A_{\mathrm{NO}}, z)$ — completely independent of $r^* = (r_0^*, \dots, r_{s_0-1}^*)$ — and $D_{\mathrm{NO}} \in \mathcal{D}_u$ has at most $2 n_u q_u - 1 < 2 n_u^2$ stage-$u$ oracle gates, the union bound gives
  $$\Pr_{\Omega_u, z}[\mathcal{E}_{\mathrm{hit}}(I)] \le \frac{2 n_u^2}{2^{2 n_u}}.$$

Now suppose for a given $(\omega, z)$ and $I \in \mathcal{I}_u$ that $\omega \notin \mathcal{E}_{\mathrm{ckt}}$ and $(\omega, z) \notin \mathcal{E}_{\mathrm{coup}}(I) \cup \mathcal{E}_{\mathrm{hit}}(I)$. Let $D_{\mathrm{YES}} := M_z^{A_{\mathrm{YES}}(\omega)}(I)$. We claim $D_{\mathrm{YES}}$ **cannot** be a circuit in $\mathcal{D}_u$ computing $f_u$ on $A_{\mathrm{YES}}(\omega)$:
- Since $(\omega, z) \notin \mathcal{E}_{\mathrm{coup}}(I)$, we have $D_{\mathrm{YES}} = D_{\mathrm{NO}}$.
- If $D_{\mathrm{NO}} \in \mathcal{D}_u$, then since $\omega \notin \mathcal{E}_{\mathrm{ckt}}$, there exists a lexicographically first $x_0 \in \{0,1\}^{n_u}$ with $D_{\mathrm{NO}}^{A_{\mathrm{NO}}(\omega)}(x_0) \neq f_u(x_0)$.
- Since $(\omega, z) \notin \mathcal{E}_{\mathrm{hit}}(I)$, evaluating $D_{\mathrm{NO}}$ on $x_0$ under $A_{\mathrm{NO}}(\omega)$ never queries any entry where $A_{\mathrm{NO}}(\omega)$ and $A_{\mathrm{YES}}(\omega)$ differ; by induction along a topological ordering of $D_{\mathrm{NO}}$, $D_{\mathrm{NO}}^{A_{\mathrm{YES}}(\omega)}(x_0) = D_{\mathrm{NO}}^{A_{\mathrm{NO}}(\omega)}(x_0) \neq f_u(x_0)$, so $D_{\mathrm{YES}}$ fails to compute $f_u$ on $A_{\mathrm{YES}}(\omega)$.

For each $\omega \in \Omega_u$ and $I \in \mathcal{I}_u$, let $P_I(\omega) := \Pr_z[M_z^{A_{\mathrm{YES}}(\omega)}(I) \text{ outputs } D \in \mathcal{D}_u \text{ computing } f_u \text{ on } A_{\mathrm{YES}}(\omega)]$. By the claim above, for every $\omega \in \Omega_u$,
$$\max_{I \in \mathcal{I}_u} P_I(\omega) \le \mathbf{1}_{\mathcal{E}_{\mathrm{ckt}}}(\omega) + \sum_{I \in \mathcal{I}_u} \Big(\Pr_z[\mathcal{E}_{\mathrm{coup}}(I) \mid \omega] + \Pr_z[\mathcal{E}_{\mathrm{hit}}(I) \mid \omega]\Big).$$
Taking expectations over $\Omega_u$ and applying Lemma 2b and stage condition 3 (with $|\mathcal{I}_u| \le 9 n_u^2 + 1 < 10 n_u^2$ and $n_u \ge 256$):
$$\mathbb{E}_{\Omega_u}\!\left[\max_{I \in \mathcal{I}_u} P_I(\omega)\right] \le \frac{1}{1024} + (9 n_u^2 + 1) \left(\frac{n_u^{8 d_u} + 2 n_u^2}{2^{2 n_u}} + \frac{1}{n_u^5}\right) < \frac{1}{1024} + \frac{1}{1000} + \frac{10}{256^3} < \frac{1}{400}.$$
Hence there exists a deterministic outcome $\omega^* \in \Omega_u$ such that $\max_{I \in \mathcal{I}_u} P_I(\omega^*) < \frac{1}{400}$. We set $A_u := A_{\mathrm{YES}}(\omega^*)$.

#### Case 2: $\mathrm{mode}_u = \mathsf{GapDec}$

Here $I_u = \langle C_{\mathrm{big}}, 0^{s_{\mathrm{YES}}} \rangle$. For each $\omega \in \Omega_u$, let
$$\Delta(\omega) := \Big|\Pr_z\big[M_z^{A_{\mathrm{YES}}(\omega)}(I_u) = 1\big] - \Pr_z\big[M_z^{A_{\mathrm{NO}}(\omega)}(I_u) = 1\big]\Big| \le \Pr_z\big[\mathcal{E}_{\mathrm{coup}}(I_u) \mid \omega\big].$$
By Lemma 1 and stage condition 3,
$$\mathbb{E}_{\Omega_u}[\Delta(\omega)] \le \Pr_{\Omega_u, z}[\mathcal{E}_{\mathrm{coup}}(I_u)] \le \frac{n_u^{8 d_u}}{2^{2 n_u}} + \frac{1}{n_u^5} < \frac{1}{1000}.$$
By Markov's inequality, $\Pr_{\Omega_u}[\Delta(\omega) \ge 1/3] \le 3 \cdot \mathbb{E}_{\Omega_u}[\Delta(\omega)] < \frac{3}{1000}$. Since $\Pr_{\Omega_u}[\mathcal{E}_{\mathrm{ckt}}] \le \frac{1}{1024}$ by Lemma 2b and $\frac{3}{1000} + \frac{1}{1024} < 1$, there exists a deterministic $\omega^* \in \Omega_u \setminus \mathcal{E}_{\mathrm{ckt}}$ with $\Delta(\omega^*) < 1/3$.
- Because $\omega^* \notin \mathcal{E}_{\mathrm{ckt}}$, we have $\mathrm{size}_G^{A_{\mathrm{NO}}(\omega^*)}(C_{\mathrm{big}}) \ge 2 n_u q_u$ and $\mathrm{size}_W^{A_{\mathrm{NO}}(\omega^*)}(C_{\mathrm{big}}) \ge 2 n_u^2 q_u$.
- Because $\Delta(\omega^*) < 1/3$, we cannot simultaneously have $\Pr_z[M_z^{A_{\mathrm{YES}}(\omega^*)}(I_u) = 1] \ge 2/3$ and $\Pr_z[M_z^{A_{\mathrm{NO}}(\omega^*)}(I_u) = 1] \le 1/3$.
- If $\Pr_z[M_z^{A_{\mathrm{YES}}(\omega^*)}(I_u) = 1] < 2/3$, we set $A_u := A_{\mathrm{YES}}(\omega^*)$; otherwise $\Pr_z[M_z^{A_{\mathrm{NO}}(\omega^*)}(I_u) = 1] > 1/3$, and we set $A_u := A_{\mathrm{NO}}(\omega^*)$.

### 5.3. Verification of Theorem 1 for the Limit Oracle $A := \bigcup_{u \ge 1} A_u$

Because stage $u$ only sets oracle answers at lengths in $(n_u, 4n_u)$ and $n_{u+1} > R_u \ge 4 n_u$, the limit oracle $A = \bigcup_{u \ge 1} A_u$ is well-defined and agrees with $A_u$ on all strings of length $\le R_u$.

Now let $M$ be *any* worst-case or expected-polynomial-time probabilistic oracle machine with adaptive access to $\mathsf{NP}^A$ (or $\mathsf{NP}^{A,f}$). Applying Section 2.3 (syntactic Markov truncation first — after $3$-run majority amplification in Item 3 — followed by $K^A$/$K^{A,f}$ query padding) yields a **worst-case** $L_{\mathrm{in}}^d$-time machine $M'$ querying $K^A$ (or $K^{A,f}$) for all sufficiently large $L_{\mathrm{in}}$ on every oracle; let $e$ be the index of $M'$ in our enumeration. Let $\alpha(n) = o(n / \log n)$ be *any* sub-$n/\log n$ approximation ratio. Fix $\mathrm{meas} \in \{G, W\}$ and $\mathrm{mode} \in \{\mathsf{Learn}, \mathsf{Search}, \mathsf{GapDec}\}$.

Consider the infinite sequence of stages $u$ with $(e_u, d_u, \mathrm{mode}_u, \mathrm{meas}_u) = (e, d, \mathrm{mode}, \mathrm{meas})$ and $\ell_u = 1, 2, 3, \dots$. Along all these stages, $c_u = 8d + 5$ is a **fixed constant** independent of $\ell_u$, while $n_u \ge 2^{\ell_u} \to \infty$ (hence $L_{\mathrm{in}} \ge n_u \to \infty$, so for all sufficiently large $\ell_u$ the $L_{\mathrm{in}}^d$-clocked machine $M_e$ simulates $M'$ identically without ever exceeding its clock). Compute the circuit-size ratio threshold of $\mathcal{D}_u$:
- For $\mathrm{meas} = G$: $s_{\mathrm{YES}} = 5 n_u + 1$, and any circuit outside $\mathcal{D}_u$ has $\mathrm{size}_G(D) \ge 2 n_u q_u$, giving ratio
  $$\frac{2 n_u q_u}{5 n_u + 1} > \frac{q_u}{3} = \frac{1}{3} \left\lfloor \frac{n_u}{4(8d+5)\lceil \log_2 n_u \rceil} \right\rfloor.$$
- For $\mathrm{meas} = W$: $s_{\mathrm{YES}} = 9 n_u^2$, and any circuit outside $\mathcal{D}_u$ has $\mathrm{size}_W(D) \ge 2 n_u^2 q_u$, giving ratio
  $$\frac{2 n_u^2 q_u}{9 n_u^2} = \frac{2 q_u}{9} = \frac{2}{9} \left\lfloor \frac{n_u}{4(8d+5)\lceil \log_2 n_u \rceil} \right\rfloor.$$

In both cases, the ratio threshold is $\ge \frac{2 q_u}{9} = \Omega_d(n_u / \log n_u)$. Since $\alpha(n) = o(n / \log n)$ and $d$ is fixed for $M'$, for all sufficiently large $\ell_u$ we have
$$\alpha(n_u) < \frac{2 q_u}{9},$$
and hence every circuit $D$ of size $\le \alpha(n_u) \cdot s_{\mathrm{YES}}$ belongs to $\mathcal{D}_u$ (while in the NO case of $\mathsf{GapDec}$, $\mathrm{size}^A(C_{\mathrm{big}}) \ge \frac{2 q_u}{9} \cdot s_{\mathrm{YES}} > \alpha(n_u) \cdot s_{\mathrm{YES}}$). Because the behavior of $M'$ and all circuits in $\mathcal{D}_u$ on stage $u$ depends only on $A_u$, stage $u$ permanently forces $M'$ to fail on $A$ for every sufficiently large $\ell_u$ — achieving success probability $< \frac{1}{400}$ simultaneously on every $I \in \mathcal{I}_u$ (in particular, simultaneously on both $\langle C_{\mathrm{big}} \rangle$ and all $\langle C_{\mathrm{big}}, 0^s \rangle$ in mode $\mathsf{Search}$), or violating the $(2/3, 1/3)$ gap-decision thresholds in mode $\mathsf{GapDec}$. By Section 2.3 (applied on the final limit oracle $A$), this transfers directly to $M$ (yielding success probability $< \frac{1}{400} + \frac{1}{20} = \frac{21}{400} < \frac{1}{10}$ in Items 1–2, and violating $(2/3, 1/3)$ in Item 3 via $\frac{20}{27} - \frac{3}{100} = \frac{1919}{2700} > \frac{2}{3}$ and $\frac{7}{27} < \frac{1}{3}$) for infinitely many $n_u$. This proves all three parts of Theorem 1. $\square$

---

## 6. Tightness Remark: Comparison with Bshouty et al.'s Relativizing Upper Bound

Bshouty et al.'s (1996) algorithm relativizes verbatim to any oracle $A$: given a target size $s$ and a halving threshold $\varepsilon = n^{-c}$ (for any constant $c \ge 1$), it runs in time $\mathrm{poly}(n^c, s)$ with adaptive $\mathsf{NP}^{A,f}$ queries to obtain a surviving set $\mathcal{C}^* \subseteq \mathcal{C}_s^A$ such that $\Pr_{C \in \mathcal{C}^*}[C^A(x) \neq f(x)] \le \varepsilon$ for every $x \in \{0,1\}^n$, and then outputs $\mathrm{MAJ}(C_1, \dots, C_k)$ for $k$ uniform random samples from $\mathcal{C}^*$. A union bound over $\{0,1\}^n$ succeeds whenever
$$2^n \sum_{j = (k+1)/2}^{k} \binom{k}{j} \varepsilon^j (1-\varepsilon)^{k-j} < 1,$$
which holds for $k = \Theta\big(\frac{n}{c \log n}\big)$ (since $(4\varepsilon)^{k/2} < 2^{-n}$ at $k > \frac{2n}{c \log_2 n - 2}$).

Our proof of Theorem 1 matches this exact trade-off:
- A polynomial-time machine running in time $L^d$ is defeated by noise rate $p = n^{-(8d+5)}$ with gap $\Omega\big(\frac{n}{d \log n}\big)$;
- Conversely, a machine with a *larger* polynomial time budget $T \gg n^{8d+5}$ can break stage $u$ by testing $O(n \cdot n^{8d+5})$ inputs in a single $\mathsf{NP}^A$ query to isolate $r^*$, mirroring how increasing $c$ in Bshouty et al.'s algorithm improves the constant factor in $O(n/\log n)$ at the cost of a higher polynomial runtime $n^{O(c)}$.

Hence $O(n/\log n)$ is the exact relativizing threshold for polynomial-time $\mathsf{ZPP}^{\mathsf{NP}}$ (and $\mathsf{BPP}^{\mathsf{NP}}$) circuit minimization and exact black-box learning.

---

## 7. Companion Structural Proposition for Problem 4 (Status: Open)

Problem 4 of Aaronson (`subtle.tex` L1588–1593) asks whether black-box learning is possible in $\mathsf{P}_{||}^{\mathsf{NP}}$ or $\mathsf{ZPP}_{||}^{\mathsf{NP}}$ under a plausible computational assumption, or impossible in $\mathsf{P}_{||}^{\mathsf{NP}}$ under a plausible computational assumption. We record the following unconditional reduction (which does *not* resolve Problem 4, because succinct polynomial-gap circuit minimization is not currently known to be hard for $\mathsf{P}_{||}^{\mathsf{NP}}$ under standard assumptions):

**Proposition 2 (Black-Box Learning in $\mathsf{P}_{||}^{\mathsf{NP}}$ Implies Parallel-$\mathsf{NP}$ Gap Circuit Minimization).**
*Suppose black-box learning is possible in $\mathsf{P}_{||}^{\mathsf{NP}}$: there exists a deterministic polynomial-time machine $M$ making nonadaptive queries to $\mathsf{NP}^f$ such that, whenever $f : \{0,1\}^n \to \{0,1\}$ has circuit size at most $s$, $M^f(\langle 0^n, 0^s \rangle)$ outputs a circuit computing $f$ of size at most $(n+s)^c$ (for a fixed constant $c \ge 1$). Then the $(n+s)^c$-gap succinct circuit minimization promise problem — given an explicit Boolean circuit $C$ on $n$ inputs and $0^s$, distinguish $\mathrm{size}(C) \le s$ (YES) from $\mathrm{size}(C) > (n+s)^c$ (NO) — is decidable in $\mathsf{P}_{||}^{\mathsf{NP}}$.*

*Proof.* Given $(C, 0^s)$, instantiate $f := C$. Since evaluating $C(x)$ takes deterministic polynomial time, every $\mathsf{NP}^C$ query $Q_1, \dots, Q_q$ ($q = \mathrm{poly}(|C|, n, s)$) generated by $M^C(\langle 0^n, 0^s \rangle)$ is an ordinary $\mathsf{NP}$ query on input $(C, 0^s)$. Consider the two-round parallel $\mathsf{NP}$ protocol:
- **Round 1:** Query $Q_1, \dots, Q_q$ in parallel to obtain the answer vector $a \in \{0,1\}^q$, and deterministically run $M$'s post-processing on $a$ to obtain a string $C^*$.
- **Round 2:** If $C^*$ does not encode a valid circuit of size $\le (n+s)^c$, reject; otherwise issue one $\mathsf{NP}$ query $Q_{\mathrm{neq}}(C, C^*)$ asking "$\exists x \in \{0,1\}^n : C(x) \neq C^*(x)$" and accept iff $Q_{\mathrm{neq}}$ returns `NO`.

Correctness is immediate: if $\mathrm{size}(C) \le s$, then $M^C(\langle 0^n, 0^s \rangle)$ outputs a valid circuit $C^*$ of size $\le (n+s)^c$ equivalent to $C$, so $Q_{\mathrm{neq}}$ returns `NO` and the protocol accepts; if $\mathrm{size}(C) > (n+s)^c$, no circuit of size $\le (n+s)^c$ is equivalent to $C$, so the protocol rejects.

Finally, by the Buss–Hay (1991) census collapse of two rounds of parallel $\mathsf{NP}$ queries into one round ($\mathsf{P}_{||}^{\mathsf{NP}}$): in a single parallel round, submit for every $k \in \{1, \dots, q\}$ the two $\mathsf{NP}$ queries:
- $U_k$: "Do there exist $k$ distinct indices $j_1 < \dots < j_k$ in $\{1, \dots, q\}$ and accepting $\mathsf{NP}$-witnesses for $Q_{j_1}, \dots, Q_{j_k}$?"
- $V_k$: "Do there exist $k$ distinct indices $j_1 < \dots < j_k$ in $\{1, \dots, q\}$ with accepting witnesses for $Q_{j_1}, \dots, Q_{j_k}$ such that, letting $a \in \{0,1\}^q$ be the indicator vector of $\{j_1, \dots, j_k\}$ and $C^*$ be $M$'s output on $a$, either $C^*$ is not a valid circuit of size $\le (n+s)^c$ or there exists $x \in \{0,1\}^n$ with $C(x) \neq C^*(x)$?"

From $U_1, \dots, U_q$, the machine determines the exact census $k^* := \max(\{0\} \cup \{k : U_k = 1\})$. For $k = k^*$, the *only* subset of $k^*$ queries all having accepting witnesses is the true set of accepting Round-1 queries (so $a$ is uniquely determined to be the true Round-1 answer vector), and hence $V_{k^*} = 0$ if and only if the two-round protocol accepts (with the edge case $k^* = 0$ checked directly by querying $Q_{\mathrm{neq}}(C, C^*_0)$ for $a = 0^q$). Thus the entire decision executes in $\mathsf{P}_{||}^{\mathsf{NP}}$. $\square$

*Obstruction note for Problem 4:* On the positive side, parallelizing Bshouty et al.'s halving test $|\mathcal{B}(X_i)| \le \frac{2}{3}|\mathcal{B}(X_{i-1})|$ inside an $\mathsf{NP}^f$ query (as in Aaronson's Theorem 11 under $\mathsf{P}=\mathsf{NP}$) requires certifying an upper bound on $|\mathcal{B}(X_i)|$ inside $\mathsf{NP}$, which hits $\mathsf{coAM} \subseteq \mathsf{NP}$ (collapsing $\mathsf{NP} = \mathsf{coNP}$) rather than standard derandomization ($\mathsf{AM} = \mathsf{NP}$). On the negative side, black-box learning in $\mathsf{P}_{||}^{\mathsf{NP}}$ can be simulated without an $f$-oracle only when $\mathsf{NP}^f \subseteq \mathsf{NP}$ (e.g., $f \in \mathsf{NP} \cap \mathsf{coNP}$ or explicit circuits $f = C$); in the former case it is consistent with $\mathsf{P} = \mathsf{NP} \cap \mathsf{coNP}$, and in the latter case Proposition 2 reduces impossibility to ruling out $\mathsf{P}_{||}^{\mathsf{NP}}$ algorithms for polynomial-gap succinct circuit minimization, a problem already inside $\mathsf{ZPP}^{\mathsf{NP}}$ (and $\mathsf{P}^{\mathsf{NP}}$ under derandomization) whose hardness even for $\mathsf{P}^{\mathsf{NP}}$ remains open.

---

## 8. Mechanical Verification

The companion script [`verify.py`](verify.py) (pure Python stdlib, zero floating-point/complex arithmetic, zero `ast.Div` `/`, `-W error`-clean, exact `int`/`Fraction` arithmetic throughout) independently checks:
1. **Suite 1 (Lemma 2a):** Exact DP computation of Bayes-optimal adaptive decision trees of depth $s_0 q - 1$ over $(B, T)$, cross-checked by brute-force enumeration over the full sample space, confirming error $\ge p^{q-1}/2$ (and exact per-leaf posterior bounds) across finite parameter regimes.
2. **Suite 2 (Lemma 1):** Exact enumeration of the full coupled probability space $\Omega = (B, r^*, E)$ for multiple adaptive $\mathsf{P}^{\mathsf{NP}^{A,f}}$ machines, verifying exact Case A $\le T^2/2^m$, Case B $\le T^2 p$, and total transcript discrepancy $\le T^2/2^m + T^2 p$.
3. **Suite 3 (Lemma 2b):** Exact enumeration of a multi-column adaptive cross-column circuit $D$, verifying stopping-set conditional independence at every reachable history, per-step bound $\Pr[G_t \mid \mathcal{F}_{t-1}] \le 1 - \delta$, and multi-column bound $\Pr[\forall x, D^A(x) = f(x)] \le (1 - \delta)^M$.
4. **Suite 4 (Exact Stage-$u$ Parameters & Inequalities):** Exact integer/`Fraction` verification of Bernoulli decay $(1-\delta)^M \le 2^{-\lfloor M/r \rfloor}$, length disjointness, circuit encoding length $L_{\mathrm{in}} < n_u^4$, circuit count $|\mathcal{D}_u| \le 2^{20 n_u^4 \lceil \log_2 n_u \rceil}$, error sum $< 1/400$, Gap-Decision Markov bound, and $\Omega_d(n_u/\log n_u)$ ratio across $d \in \{1, 2, 3, 4, 5, 10\}$.
5. **Suite 5 (Explicit $C_{\mathrm{big}}$ / $C_{\mathrm{small}}$ Circuits):** Concrete DAG construction, exhaustive evaluation on all $2^n$ inputs confirming $C_{\mathrm{big}}^{A_{\mathrm{YES}}} \equiv C_{\mathrm{small}}^{A_{\mathrm{YES}}}$, and exact gate/wire/encoding-length checks.
6. **Suite 6 (Bshouty et al. Tightness & Buss–Hay Census):** Exact `Fraction` binomial-tail verification of Bshouty et al.'s $\Theta(n/(c \log n))$ upper bound, plus exact verification of Proposition 2's 1-round Buss–Hay simulation on finite oracle instances.
7. **Suite 7 (AST Self-Audit):** Verifies pure stdlib imports, zero `ast.Div`, zero `float`/`complex`, and nonnegative `pow`/`**` exponents.
