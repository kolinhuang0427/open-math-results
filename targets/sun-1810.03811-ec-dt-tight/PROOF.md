# Resolution of Sun–Sun–Wu–Xia (2018) Open Problem 2: $\operatorname{EC}(f) = O\!\left(\operatorname{D}(f)^2 / \log \operatorname{D}(f)\right)$

- **Target:** `targets/sun-1810.03811-ec-dt-tight`
- **Source:** Xiaoming Sun, Yuan Sun, Kewen Wu, and Zhiyu Xia, *"On the Relationship between Energy Complexity and other Boolean Function Measures"*, `arXiv:1810.03811v2` (*COCOON 2019*; *J. Comb. Optim.* 2021, `doi:10.1007/s10878-020-00689-8`), Section 5, Open Problem 2 (`ms.tex`, lines 460–466).
- **Status:** **RESOLVED (NO / Disproved)** — written proof, internally audited (Gate 5 approved — Report `#454`; exact-arithmetic verification, not externally peer-reviewed or Lean-formalized).
- **Main Result:** The quadratic upper bound $\operatorname{EC}(f) = O(\operatorname{D}(f)^2)$ (Theorem 1 of Sun et al.) is **not tight**, and their conjecture that $\operatorname{EC}(h) = \Theta(n^2)$ for every $h \in \mathcal{H}_n$ is **false**. For every Boolean function $f : \{0, 1\}^m \to \{0, 1\}$ with $d := \operatorname{D}(f) \ge 2$,
  $$\operatorname{EC}(f) \;\le\; \frac{13\, d^2}{\log_2 d},$$
  and for every $f$ with $d := \operatorname{D}(f) \ge 16$,
  $$\operatorname{EC}(f) \;\le\; \frac{d^2}{2 \log_2 d} \;+\; \frac{d^2\bigl(3 \log_2 \log_2 d + 41\bigr)}{(\log_2 d)^2} \;=\; \left(\frac{1}{2} + O\!\left(\frac{\log \log d}{\log d}\right)\right)\frac{d^2}{\log_2 d}.$$
  Consequently, $\operatorname{EC}(f) = o(\operatorname{D}(f)^2)$ for all Boolean functions $f$, and $\operatorname{EC}(h) \le \bigl(\frac{1}{2} + o(1)\bigr)\frac{n^2}{\log_2 n} = o(n^2)$ for every $h \in \mathcal{H}_n$.

---

## 1. Model and Exact Definitions

We follow Section 2 of Sun–Sun–Wu–Xia (`arXiv:1810.03811v2`, `ms.tex` lines 174–256) verbatim:

- For a positive integer $m$, a Boolean function is a map $f : \{0, 1\}^m \to \{0, 1\}$; write $[m] := \{1, \dots, m\}$.
- A *Boolean circuit* $\mathcal{C}$ over the standard basis $\mathcal{B} = \{\vee_2, \wedge_2, \neg\}$ is a finite directed acyclic graph (DAG) with input gates of in-degree $0$ representing the variables $x_1, \dots, x_m$, inner gates labeled from $\{\vee_2, \wedge_2, \neg\}$ (fan-in $2$ for $\vee_2, \wedge_2$; fan-in $1$ for $\neg$; unlimited fan-out for all gates), and a designated output gate. *(No constant input gates are used anywhere in our construction. In fact, as noted in Section 3.4, the resulting circuit is a simple DAG with no parallel edges, satisfies Remark 1 of Sun et al., and after dead-gate pruning has a unique output gate of out-degree $0$ that is an inner gate for all $d \ge 2$.)*
- Under an input $x \in \{0, 1\}^m$, an inner gate is *activated* if it outputs $1$ (note that $\neg$-gates are inner gates and are counted whenever they output $1$, including leaf negations $\neg x_i$; the output gate is also counted when it is an inner gate and outputs $1$; input gates are not counted). Write $\operatorname{EC}(\mathcal{C}, x)$ for the number of activated inner gates of $\mathcal{C}$ on $x$,
  $$\operatorname{EC}(\mathcal{C}) := \max_{x \in \{0, 1\}^m} \operatorname{EC}(\mathcal{C}, x), \qquad \operatorname{EC}(f) := \min_{\mathcal{C} \text{ computes } f} \operatorname{EC}(\mathcal{C}).$$
- The *(deterministic) decision tree complexity* $\operatorname{D}(f)$ is the minimum depth (worst-case number of variable queries) of a rooted ordered binary decision tree $\mathcal{T}$ computing $f$, where internal nodes query variables $x_i$ (branching left on $0$ and right on $1$) and leaves are labeled $0$ or $1$.
- For $n \ge 1$, $\mathcal{H}_n$ is the class of non-degenerated Boolean functions on $2^n - 1$ variables admitting a depth-$n$ decision tree whose $2^n - 1$ internal nodes are labeled by $2^n - 1$ distinct variables, with arbitrary leaf labels in $\{0, 1\}$.

**Intuition.** Sun et al.'s Theorem 1 ($\operatorname{EC}(f) \le \frac{1}{2} d^2 + O(d)$) advances one level of $\mathcal{T}$ at a time: given the $1$-hot indicator $(p_u)_{u \in \{0, 1\}^k}$ of the active depth-$k$ node $u_k(x)$, it computes the next branch bit $y_k = \bigvee_u (p_u \wedge x_{\operatorname{var}(u)})$ via a $1$-hot $\operatorname{OR}_{2^k}$ tree of energy $k$, negates $y_k$, and advances to depth $k + 1$. Summing $k$ over $k = 1, \dots, d - 1$ yields $\frac{1}{2} d^2$.

Our construction advances **$b$ levels at a time** (from depth $k$ to depth $k + b$), enumerating all $M = 2^b$ candidate $b$-bit local branch suffixes $s^{(1)}, \dots, s^{(M)} \in \{0, 1\}^b$ in **strictly decreasing lexicographic order** ($1^b$ down to $0^b$). Testing only the *$1$-branches* of $s^{(t)}$ (using **no** negations of variables in the $b$-level subtree), the true suffix $s^*$ is the **first** $s^{(t)}$ that fires; sequential gating by $\neg w_1 \wedge \dots \wedge \neg w_{t-1}$ suppresses all $t > t^*$, so **at most one** $\operatorname{OR}_{2^k}$ tree activates per $b$-level block (costing $\le k$ instead of $b k$), at an overhead of only $O(2^b)$ gates per block. Choosing $b = 1$ recovers Theorem 1 ($\frac{1}{2} d^2 + O(d)$); choosing $b = d$ recovers Theorem 2 ($O(2^d)$); choosing $b \approx \log_2 d - \log_2 \log_2 d$ achieves $\bigl(\frac{1}{2} + o(1)\bigr) \frac{d^2}{\log_2 d}$ while preserving $O(2^d)$ circuit size.

---

## 2. Two Elementary Helper Lemmas

### Lemma 1 (1-Hot Balanced `OR`-Tree)
For every integer $L \ge 1$ and any $L$ pairwise distinct wires $z_1, \dots, z_L$, define a wire $\operatorname{ORtree}(z_1, \dots, z_L)$ recursively by:
- if $L = 1$, return $z_1$ (adding $0$ gates);
- if $L \ge 2$, let $m_1 := \lfloor L / 2 \rfloor \ge 1$ and $m_2 := L - m_1 = \lceil L / 2 \rceil \ge 1$, and return a fresh $\vee_2$-gate taking $\operatorname{ORtree}(z_1, \dots, z_{m_1})$ and $\operatorname{ORtree}(z_{m_1 + 1}, \dots, z_L)$ as inputs.

Then $\operatorname{ORtree}(z_1, \dots, z_L)$ introduces exactly $L - 1$ new $\vee_2$-gates (and no other gates), forms a tree (hence a simple DAG), and computes $\bigvee_{i=1}^L z_i$. Moreover, on any Boolean assignment to $(z_1, \dots, z_L)$:
1. if $\sum_{i=1}^L z_i = 0$, then **no** new $\vee_2$-gate outputs $1$;
2. if $\sum_{i=1}^L z_i = 1$, then **at most $\lceil \log_2 L \rceil$** new $\vee_2$-gates output $1$ (and if $L = 1$, $0$ new gates).

*Proof.* By induction on $L$. For $L = 1$, there are $0 = 1 - 1 = \lceil \log_2 1 \rceil$ new gates and the wire computes $z_1$. For $L \ge 2$, the two recursive calls produce $(m_1 - 1) + (m_2 - 1)$ disjoint new $\vee_2$-gates plus $1$ fresh root $\vee_2$-gate (with two distinct incoming wires because $z_1, \dots, z_L$ are pairwise distinct), giving $L - 1$ new gates computing $\bigl(\bigvee_{i=1}^{m_1} z_i\bigr) \vee \bigl(\bigvee_{i=m_1+1}^L z_i\bigr) = \bigvee_{i=1}^L z_i$. Let $p := \lceil \log_2 L \rceil \ge 1$, so $L \le 2^p$. Then $m_1 \le m_2 = \lceil L / 2 \rceil \le 2^{p - 1}$, whence $\lceil \log_2 m_1 \rceil \le \lceil \log_2 m_2 \rceil \le p - 1$. If all $z_i = 0$, neither subtree activates any gate and both inputs to the root are $0$, so the root outputs $0$. If exactly one $z_i = 1$, it lies in exactly one half: the other subtree activates $0$ gates, the active subtree activates at most $p - 1$ gates by induction, and the root adds $1$, for at most $p$ activated gates in total. $\square$

### Lemma 2 (Uniform Read-Once-Path Padding)
Let $f : \{0, 1\}^m \to \{0, 1\}$ be a non-constant Boolean function with $d := \operatorname{D}(f) \ge 1$. Then $d \le m$, and $f$ is computed by a complete binary decision tree $\mathcal{T}$ of uniform depth $d$, specified by:
- internal-node labels $\operatorname{var} : \{0, 1\}^{\le d - 1} \to [m]$, where $\{0, 1\}^{\le t} := \bigcup_{j=0}^t \{0, 1\}^j$ (root $= \varepsilon$; left child of $u$ is $u 0$; right child is $u 1$), such that along every root-to-leaf path $\ell = \ell_0 \ell_1 \dots \ell_{d-1} \in \{0, 1\}^d$, the $d$ variable indices $\operatorname{var}(\ell_{<0}), \operatorname{var}(\ell_{<1}), \dots, \operatorname{var}(\ell_{<d-1})$ are pairwise distinct (here $\ell_{<j} := \ell_0 \dots \ell_{j-1}$ and $\ell_{<0} := \varepsilon$); and
- leaf labels $\operatorname{val} : \{0, 1\}^d \to \{0, 1\}$, with $L_1 := \{\ell \in \{0, 1\}^d : \operatorname{val}(\ell) = 1\}$ satisfying $1 \le |L_1| \le 2^d - 1$.

*Proof.* Querying all $m$ variables in order yields a depth-$m$ decision tree for $f$, so $d \le m$. Start from an optimal decision tree $\mathcal{T}_0$ of depth $d$ for $f$. First, eliminate any repeated variable along a root-to-leaf path: if a node $v$ queries $x_i$ and an ancestor of $v$ already queried $x_i$ with outcome $c \in \{0, 1\}$, replace the subtree rooted at $v$ by its $c$-child (never increasing depth and preserving the computed function). Next, while some leaf $v$ labeled $c \in \{0, 1\}$ lies at depth $j < d$, since $j < d \le m$ there exists $i \in [m]$ not queried on the path from the root to $v$; replace $v$ by an internal node labeled $x_i$ whose left and right children are both leaves labeled $c$. This preserves both the computed function and the distinctness of variables on every root-to-leaf path, and terminates with a complete binary tree $\mathcal{T}$ of uniform depth $d$. Because $f$ is non-constant, $\mathcal{T}$ must have at least one leaf labeled $1$ and at least one leaf labeled $0$, so $1 \le |L_1| \le 2^d - 1$. $\square$

---

## 3. Main Block-Batched Construction

### Theorem 1 (Parameterized Block-Batched Upper Bound)
Let $f : \{0, 1\}^m \to \{0, 1\}$ be a non-constant Boolean function with $d := \operatorname{D}(f) \ge 1$, and let $b \in \{1, \dots, d\}$ be any integer. Then there exists a Boolean circuit $\mathcal{C}_{f, b}$ over $\mathcal{B} = \{\vee_2, \wedge_2, \neg\}$ (with no constant input gates) computing $f$ such that, setting $q := \lceil d / b \rceil$, $b_r := b$ for $0 \le r \le q - 2$, $b_{q-1} := d - (q - 1) b \in \{1, \dots, b\}$, and $k_r := r b$:
$$\operatorname{EC}(\mathcal{C}_{f, b}) \;\le\; \bigl(2^{b_0} + b_0 - 2\bigr) \;+\; \sum_{r=1}^{q-1} \bigl(k_r + 3 \cdot 2^{b_r} - 3\bigr) \;+\; d \;\le\; \frac{d^2}{2 b} + \frac{3 d \cdot 2^b}{b} + 3 \cdot 2^b + \frac{3 d}{2} + b.$$
*(When $q = 1$, i.e. $b = d$, we have $b_0 = d$ and the sum over $r = 1, \dots, q - 1$ is empty, equal to $0$.)*

### 3.1. Construction of $\mathcal{C}_{f, b}$

Apply Lemma 2 to obtain the complete depth-$d$ decision tree $\mathcal{T} = (\operatorname{var}, \operatorname{val})$ computing $f$. For any $x \in \{0, 1\}^m$ and any depth $k \in \{0, 1, \dots, d\}$, let $u_k(x) \in \{0, 1\}^k$ denote the unique node at depth $k$ visited during the evaluation of $\mathcal{T}$ on $x$ (so $u_0(x) = \varepsilon$, $u_{k+1}(x) = u_k(x) \cdot x_{\operatorname{var}(u_k(x))}$, and $f(x) = \operatorname{val}(u_d(x))$).

Note that $0 = k_0 < k_1 < \dots < k_q = d$ (where $k_r = r b$ for $0 \le r \le q - 1$ and $k_q := k_{q-1} + b_{q-1} = d$). Note that every $b_r \in \{1, \dots, b\}$, and for $r \ge 1$ we have $k_r = r b \ge b \ge 1$.

The circuit $\mathcal{C}_{f, b}$ begins with the $m$ input gates $x_1, \dots, x_m$ and builds stages iteratively so that after stage $r$ ($0 \le r \le q - 1$), we have a family of pairwise distinct wires $\{p_u : u \in \{0, 1\}^{k_{r+1}}\}$ satisfying the **$1$-hot invariant**:
$$p_u(x) = \mathbf{1}\bigl[u = u_{k_{r+1}}(x)\bigr] \qquad \text{for all } x \in \{0, 1\}^m \text{ and } u \in \{0, 1\}^{k_{r+1}}, \tag{1}$$
together with the auxiliary invariant that if $p_u$ is an input gate (rather than an inner gate), then $p_u = x_{\operatorname{var}(v)}$ for a strict prefix $v$ of $u$.

#### Stage $r = 0$ (depth $0 \to k_1 = b_0$)
1. Let $U_0 := \{\operatorname{var}(v) : v \in \{0, 1\}^{\le b_0 - 1}\} \subseteq [m]$. For each $i \in U_0$, add one $\neg$-gate $g^\neg_i := \neg x_i$.
2. Define the wires $p_0 := g^\neg_{\operatorname{var}(\varepsilon)}$ and $p_1 := x_{\operatorname{var}(\varepsilon)}$ (no new gates).
3. For $j = 1, 2, \dots, b_0 - 1$ (skipped if $b_0 = 1$) and every $s' \in \{0, 1\}^j$, add two fresh $\wedge_2$-gates:
   $$p_{s' 0} := p_{s'} \wedge g^\neg_{\operatorname{var}(s')}, \qquad p_{s' 1} := p_{s'} \wedge x_{\operatorname{var}(s')}.$$

#### Stage $r \in \{1, \dots, q - 1\}$ (depth $k := k_r \ge 1 \to k_{r+1} = k + \beta$, where $\beta := b_r \ge 1$)
Set $M := 2^\beta \ge 2$. Enumerate all $M$ strings in $\{0, 1\}^\beta$ in **strictly decreasing lexicographic order** as $s^{(1)} >_{\mathrm{lex}} s^{(2)} >_{\mathrm{lex}} \dots >_{\mathrm{lex}} s^{(M)}$, explicitly defined by identifying $s = s_0 s_1 \dots s_{\beta - 1} \in \{0, 1\}^\beta$ with the integer $\sum_{j=0}^{\beta - 1} s_j 2^{\beta - 1 - j}$ and taking $s^{(t)}$ to be the $\beta$-bit binary representation of $M - t$ (so $s^{(1)} = 1^\beta$ and $s^{(M)} = 0^\beta$).

- **(Step 3a: Shared positive-branch prefix conjunctions.)** For each $u \in \{0, 1\}^k$, define wires $q^{(r)}_{u, \sigma}$ for all $\sigma \in \{0, 1\}^{\le \beta}$ inductively on $|\sigma|$:
  - $q^{(r)}_{u, \varepsilon} := p_u$ (wire alias, $0$ new gates);
  - for $j = 0, 1, \dots, \beta - 1$ and each $\sigma' \in \{0, 1\}^j$:
    $$q^{(r)}_{u, \sigma' 0} := q^{(r)}_{u, \sigma'} \quad (\text{wire alias, } 0 \text{ new gates}), \qquad q^{(r)}_{u, \sigma' 1} := q^{(r)}_{u, \sigma'} \wedge x_{\operatorname{var}(u \sigma')} \quad (\text{1 fresh } \wedge_2\text{-gate}).$$
  *(Using wire aliases—i.e., connecting outgoing edges directly to the existing gate $q^{(r)}_{u, \sigma'}$ via unlimited fan-out—adds exactly $\sum_{j=0}^{\beta - 1} 2^j = M - 1$ fresh $\wedge_2$-gates per $u \in \{0, 1\}^k$.)*

- **(Step 3b: Sequential reverse-lexicographic scan.)** Sequentially for $t = 1, 2, \dots, M - 1$:
  - If $t = 1$, set $\ell^{(r)}_{u, 1} := q^{(r)}_{u, s^{(1)}}$ (wire alias, $0$ new gates) for each $u \in \{0, 1\}^k$.
  - If $t \ge 2$, define a gating wire $a^{(r)}_t$:
    $$a^{(r)}_2 := \bar{w}^{(r)}_1 \quad (\text{wire alias, } 0 \text{ new gates}), \qquad a^{(r)}_t := a^{(r)}_{t-1} \wedge \bar{w}^{(r)}_{t-1} \quad (\text{1 fresh } \wedge_2\text{-gate, for } t \ge 3),$$
    and for each $u \in \{0, 1\}^k$, add one fresh $\wedge_2$-gate $\ell^{(r)}_{u, t} := a^{(r)}_t \wedge q^{(r)}_{u, s^{(t)}}$.
  - Apply Lemma 1 (with $L = 2^k \ge 2$, ordering $\{0, 1\}^k$ lexicographically) to form a fresh balanced $\vee_2$-tree $T^{(r)}_t$ over $\{\ell^{(r)}_{u, t} : u \in \{0, 1\}^k\}$, and let $w^{(r)}_t := \operatorname{ORtree}\bigl((\ell^{(r)}_{u, t})_{u \in \{0, 1\}^k}\bigr)$ be its output $\vee_2$-gate.
  - Add one fresh $\neg$-gate $\bar{w}^{(r)}_t := \neg w^{(r)}_t$.

  After $t = M - 1$, define $a^{(r)}_M := \bar{w}^{(r)}_1$ (wire alias) if $M = 2$, or $a^{(r)}_M := a^{(r)}_{M-1} \wedge \bar{w}^{(r)}_{M-1}$ ($1$ fresh $\wedge_2$-gate) if $M \ge 3$, and set the wire alias $w^{(r)}_M := a^{(r)}_M$.

- **(Step 3c: Advance $1$-hot indicators.)** For each $u \in \{0, 1\}^k$ and each $t \in \{1, \dots, M\}$, add one fresh $\wedge_2$-gate:
  $$p_{u \cdot s^{(t)}} := p_u \wedge w^{(r)}_t.$$

#### Stage 4 (Final output gate)
After stage $q - 1$, we hold $\{p_\ell : \ell \in \{0, 1\}^d\}$. Let $L_1 = \{\ell \in \{0, 1\}^d : \operatorname{val}(\ell) = 1\}$; by Lemma 2, $1 \le |L_1| \le 2^d - 1$. Apply Lemma 1 to define the designated output gate:
$$g_{\mathrm{out}} := \operatorname{ORtree}\bigl((p_\ell)_{\ell \in L_1}\bigr).$$

---

### 3.2. Proof of Correctness (and Acyclicity)

**Acyclicity.** Every new gate is constructed exclusively from input gates and gates created strictly earlier in the sequential order: Stage $0$ ($g^\neg_i$, then $p_s$ in increasing $|s|$), then Stage $r$ for $r = 1, \dots, q - 1$ (Step 3a in increasing $|\sigma|$; Step 3b for $t = 1, \dots, M - 1$ producing $a^{(r)}_t$, $\ell^{(r)}_{u, t}$, $T^{(r)}_t$ bottom-up to $w^{(r)}_t$, then $\bar{w}^{(r)}_t$; then $a^{(r)}_M$; then Step 3c), then Stage 4 bottom-up to $g_{\mathrm{out}}$. Thus $\mathcal{C}_{f, b}$ is a finite DAG over $\mathcal{B} = \{\vee_2, \wedge_2, \neg\}$.

**Correctness of Stage $0$.** Fix any $x \in \{0, 1\}^m$. Clearly $g^\neg_i(x) = 1 - x_i$ for all $i \in U_0$, so $p_0(x) = \mathbf{1}[x_{\operatorname{var}(\varepsilon)} = 0] = \mathbf{1}[0 = u_1(x)]$ and $p_1(x) = \mathbf{1}[x_{\operatorname{var}(\varepsilon)} = 1] = \mathbf{1}[1 = u_1(x)]$. By induction on $j = 1, \dots, b_0 - 1$, for every $s' \in \{0, 1\}^j$ and $c \in \{0, 1\}$, $p_{s' c}(x) = p_{s'}(x) \wedge \mathbf{1}[x_{\operatorname{var}(s')} = c] = \mathbf{1}[s' = u_j(x) \text{ and } x_{\operatorname{var}(s')} = c] = \mathbf{1}[s' c = u_{j+1}(x)]$. Hence (1) holds for $r = 0$. The gates $\{p_s : s \in \{0, 1\}^{b_0}\}$ are pairwise distinct (for $b_0 = 1$, $p_0$ is a $\neg$-gate and $p_1$ is an input gate $x_{\operatorname{var}(\varepsilon)}$; for $b_0 \ge 2$, each $p_s$ is a distinct fresh $\wedge_2$-gate).

**Correctness of Stage $r \in \{1, \dots, q - 1\}$.** Assume (1) holds at depth $k = k_r$, with pairwise distinct wires $\{p_u : u \in \{0, 1\}^k\}$ (each either an inner gate or $x_{\operatorname{var}(v)}$ for a strict prefix $v$ of $u$). Fix any $x \in \{0, 1\}^m$. Let $u^* := u_k(x) \in \{0, 1\}^k$, and write $u_{k+\beta}(x) = u^* s^*$ where $s^* = s^*_0 \dots s^*_{\beta - 1} \in \{0, 1\}^\beta$ satisfies $s^*_j = x_{\operatorname{var}(u^* s^*_{<j})}$ for every $0 \le j \le \beta - 1$. Let $t^* \in \{1, \dots, M\}$ be the unique index such that $s^{(t^*)} = s^*$.

First, by a direct induction on $|\sigma|$, Step 3a satisfies
$$q^{(r)}_{u, \sigma}(x) \;=\; p_u(x) \;\wedge\; \bigwedge_{\substack{0 \le j < |\sigma| \\ \sigma_j = 1}} x_{\operatorname{var}(u \sigma_{<j})} \qquad \text{for all } u \in \{0, 1\}^k,\; \sigma \in \{0, 1\}^{\le \beta} \tag{2}$$
(with the empty conjunction equal to $1$). Note also that for $t = 1$, $s^{(1)} = 1^\beta$ ends in $1$, so the wires $q^{(r)}_{u, s^{(1)}}$ ($u \in \{0, 1\}^k$) are pairwise distinct fresh $\wedge_2$-gates; for $t \in \{2, \dots, M - 1\}$, the wires $\ell^{(r)}_{u, t}$ ($u \in \{0, 1\}^k$) are pairwise distinct fresh $\wedge_2$-gates. Thus the distinctness hypothesis of Lemma 1 is satisfied for every tree $T^{(r)}_t$.

Next, from (2) we claim:
1. For all $u \in \{0, 1\}^k \setminus \{u^*\}$ and all $\sigma \in \{0, 1\}^{\le \beta}$, $q^{(r)}_{u, \sigma}(x) = 0$ (since $p_u(x) = 0$).
2. For $u = u^*$ and every $t \in \{1, \dots, M\}$ with $t < t^*$, $q^{(r)}_{u^*, s^{(t)}}(x) = 0$.
   *Proof:* Since $t < t^*$, $s^{(t)} >_{\mathrm{lex}} s^*$. Let $j_0 \in \{0, \dots, \beta - 1\}$ be the least index where $s^{(t)}_{j_0} \neq s^*_{j_0}$. Then $s^{(t)}_{<j_0} = s^*_{<j_0}$, $s^{(t)}_{j_0} = 1$, and $s^*_{j_0} = 0$. Thus $j = j_0$ is included in the conjunction (2) for $q^{(r)}_{u^*, s^{(t)}}(x)$, and $x_{\operatorname{var}(u^* s^{(t)}_{<j_0})} = x_{\operatorname{var}(u^* s^*_{<j_0})} = s^*_{j_0} = 0$, forcing $q^{(r)}_{u^*, s^{(t)}}(x) = 0$.
3. For $u = u^*$ and $t = t^*$, $q^{(r)}_{u^*, s^{(t^*)}}(x) = 1$ (since $p_{u^*}(x) = 1$ and $x_{\operatorname{var}(u^* s^*_{<j})} = s^*_j = 1$ for every $j$ with $s^*_j = 1$).

Now we prove by induction on $t \in \{1, \dots, M - 1\}$ that:
- (if $t \ge 2$) $a^{(r)}_t(x) = \mathbf{1}[t \le t^*]$;
- $\ell^{(r)}_{u, t}(x) = \mathbf{1}[u = u^* \text{ and } t = t^*]$ for every $u \in \{0, 1\}^k$;
- $w^{(r)}_t(x) = \mathbf{1}[t = t^*]$ and $\bar{w}^{(r)}_t(x) = \mathbf{1}[t \neq t^*]$.

*Base case $t = 1$:* By items 1–3, $\ell^{(r)}_{u, 1}(x) = q^{(r)}_{u, s^{(1)}}(x) = \mathbf{1}[u = u^* \text{ and } t^* = 1]$ (since $1 < t^*$ iff $t^* \neq 1$). By Lemma 1, $w^{(r)}_1(x) = \bigvee_u \ell^{(r)}_{u, 1}(x) = \mathbf{1}[t^* = 1]$, and $\bar{w}^{(r)}_1(x) = 1 - w^{(r)}_1(x) = \mathbf{1}[t^* \neq 1]$.

*Inductive step $t \in \{2, \dots, M - 1\}$:* By the induction hypothesis, $\bar{w}^{(r)}_{t'}(x) = \mathbf{1}[t' \neq t^*]$ for all $1 \le t' \le t - 1$, so by definition of $a^{(r)}_t$ we have $a^{(r)}_t(x) = \bigwedge_{t'=1}^{t-1} \bar{w}^{(r)}_{t'}(x) = \mathbf{1}[t \le t^*]$. Now evaluate $\ell^{(r)}_{u, t}(x) = a^{(r)}_t(x) \wedge q^{(r)}_{u, s^{(t)}}(x)$:
- if $t < t^*$, then $q^{(r)}_{u, s^{(t)}}(x) = 0$ for all $u$ (items 1 and 2), so $\ell^{(r)}_{u, t}(x) = 0$;
- if $t = t^*$, then $a^{(r)}_t(x) = 1$ and $q^{(r)}_{u, s^{(t^*)}}(x) = \mathbf{1}[u = u^*]$ (items 1 and 3), so $\ell^{(r)}_{u, t}(x) = \mathbf{1}[u = u^*]$;
- if $t > t^*$, then $a^{(r)}_t(x) = 0$, so $\ell^{(r)}_{u, t}(x) = 0$ for all $u$.

Thus $\ell^{(r)}_{u, t}(x) = \mathbf{1}[u = u^* \text{ and } t = t^*]$ in all three cases. By Lemma 1, $w^{(r)}_t(x) = \mathbf{1}[t = t^*]$, and hence $\bar{w}^{(r)}_t(x) = \mathbf{1}[t \neq t^*]$. This completes the induction.

For $t = M$, the same identity gives $w^{(r)}_M(x) = a^{(r)}_M(x) = \bigwedge_{t'=1}^{M-1} \bar{w}^{(r)}_{t'}(x) = \mathbf{1}[M \le t^*] = \mathbf{1}[t^* = M]$.

In Step 3c, since $\{s^{(1)}, \dots, s^{(M)}\} = \{0, 1\}^\beta$ is a bijection, the fresh $\wedge_2$-gates $p_{u \cdot s^{(t)}} = p_u \wedge w^{(r)}_t$ are pairwise distinct inner gates indexed by $\{0, 1\}^{k+\beta}$, and satisfy
$$p_{u \cdot s^{(t)}}(x) = p_u(x) \wedge w^{(r)}_t(x) = \mathbf{1}[u = u^* \text{ and } t = t^*] = \mathbf{1}[u \cdot s^{(t)} = u^* s^*] = \mathbf{1}[u \cdot s^{(t)} = u_{k+\beta}(x)],$$
establishing (1) for stage $r$.

**Correctness of Stage 4.** By (1) at depth $d$ and Lemma 1 (on the pairwise distinct wires $\{p_\ell : \ell \in L_1\}$), $g_{\mathrm{out}}(x) = \bigvee_{\ell \in L_1} \mathbf{1}[\ell = u_d(x)] = \mathbf{1}[u_d(x) \in L_1] = \operatorname{val}(u_d(x)) = f(x)$.

---

### 3.3. Energy Complexity Analysis

Fix an arbitrary input $x \in \{0, 1\}^m$. Every inner gate of $\mathcal{C}_{f, b}$ belongs to exactly one of the following disjoint groups:

1. **Stage $0$:**
   - The $\neg$-gates $\{g^\neg_i : i \in U_0\}$: at most $|U_0| \le \sum_{j=0}^{b_0 - 1} 2^j = 2^{b_0} - 1$ gates exist in total, so at most $2^{b_0} - 1$ are activated.
   - The $\wedge_2$-gates $\{p_s : s \in \{0, 1\}^{j+1}\}$ for each $j \in \{1, \dots, b_0 - 1\}$: as shown above, $p_s(x) = \mathbf{1}[s = u_{j+1}(x)]$, so exactly $1$ gate is activated for each $j$, contributing $b_0 - 1$ activated gates in total.
   - **Stage $0$ subtotal:** at most $(2^{b_0} - 1) + (b_0 - 1) = 2^{b_0} + b_0 - 2$.

2. **Stage $r \in \{1, \dots, q - 1\}$** (with $k = k_r = r b \ge 1$, $\beta = b_r \in \{1, \dots, b\}$, $M = 2^\beta \ge 2$):
   - *Step 3a (`∧_2`-gates $q^{(r)}_{u, \sigma' 1}$):* For every $u \neq u^*$, $q^{(r)}_{u, \sigma' 1}(x) = 0$. For $u = u^*$, there are exactly $\sum_{j=0}^{\beta - 1} 2^j = M - 1$ fresh $\wedge_2$-gates in total (the $q^{(r)}_{u^*, \sigma' 0}$ are wire aliases, not gates). Hence at most **$M - 1$** are activated.
   - *Step 3b (`¬`-gates $\bar{w}^{(r)}_t$, $t \in \{1, \dots, M - 1\}$):* At most **$M - 1$** exist in total, so at most $M - 1$ are activated.
   - *Step 3b (`∧_2`-gates $a^{(r)}_t$, $t \in \{3, \dots, M\}$):* Exactly $M - 2$ gates exist in total ($0$ if $M = 2$), so at most **$M - 2$** are activated.
   - *Step 3b (`∧_2`-gates $\ell^{(r)}_{u, t}$, $u \in \{0, 1\}^k$, $t \in \{2, \dots, M - 1\}$):* From Section 3.2, $\ell^{(r)}_{u, t}(x) = \mathbf{1}[u = u^* \text{ and } t = t^*]$, so at most **$1$** gate in this entire group is activated (namely, $1$ if $2 \le t^* \le M - 1$, and $0$ if $t^* \in \{1, M\}$).
   - *Step 3b (`∨_2`-trees $T^{(r)}_t$, $t \in \{1, \dots, M - 1\}$):* For each $t$, $\sum_{u \in \{0, 1\}^k} \ell^{(r)}_{u, t}(x) = \mathbf{1}[t = t^*]$. By Lemma 1 (with $L = 2^k$), every tree $T^{(r)}_t$ with $t \neq t^*$ activates **$0$** gates, and if $t^* \le M - 1$ then $T^{(r)}_{t^*}$ activates at most $\lceil \log_2 2^k \rceil = k$ gates (if $t^* = M$, $0$ gates are activated across all $T^{(r)}_t$). Total: at most **$k$**.
   - *Step 3c (`∧_2`-gates $p_{u \cdot s^{(t)}}$):* By (1), exactly **$1$** gate is activated.
   - **Stage $r$ subtotal:** at most
     $$(M - 1) + (M - 1) + (M - 2) + 1 + k + 1 \;=\; k + 3 M - 2.$$
     *(Sharper by $1$ — matching our stated bound $k + 3 M - 3$: if $t^* \le M - 1$, then $\bar{w}^{(r)}_{t^*}(x) = 0$ so at most $M - 2$ of the $\neg$-gates $\bar{w}^{(r)}_t$ are activated, reducing the sum to $k + 3 M - 3$; if $t^* = M$, then the $\ell^{(r)}_{u, t}$ gates and all trees $T^{(r)}_t$ activate $0$ gates, giving at most $(M - 1) + (M - 1) + (M - 2) + 0 + 0 + 1 = 3 M - 3 < k + 3 M - 3$. Thus Stage $r$ activates at most $k_r + 3 \cdot 2^{b_r} - 3$ gates in every case.)*

3. **Stage 4 (`∨_2`-tree for $g_{\mathrm{out}}$):**
   Since $\sum_{\ell \in L_1} p_\ell(x) \le \sum_{\ell \in \{0, 1\}^d} p_\ell(x) = 1$ and $1 \le |L_1| \le 2^d - 1$, Lemma 1 gives at most $\lceil \log_2 |L_1| \rceil \le d$ activated $\vee_2$-gates.

Summing over all stages establishes the first inequality of Theorem 1:
$$\operatorname{EC}(\mathcal{C}_{f, b}) \;\le\; \bigl(2^{b_0} + b_0 - 2\bigr) + \sum_{r=1}^{q-1} \bigl(k_r + 3 \cdot 2^{b_r} - 3\bigr) + d.$$
Since $b_r \le b$ for all $0 \le r \le q - 1$, we have $2^{b_0} + b_0 - 2 \le 3 \cdot 2^b + b$ and $k_r + 3 \cdot 2^{b_r} - 3 \le r b + 3 \cdot 2^b$ for $1 \le r \le q - 1$. Using $\sum_{r=1}^{q-1} r = \frac{q(q - 1)}{2}$, this yields
$$\operatorname{EC}(\mathcal{C}_{f, b}) \;\le\; b \cdot \frac{q(q - 1)}{2} + 3 q \cdot 2^b + b + d.$$
Because $q = \lceil d / b \rceil$ satisfies $q - 1 < d / b$ and $q < d / b + 1$ (with $q - 1 \ge 0$), we obtain $b \cdot \frac{q(q - 1)}{2} \le \frac{b}{2} \bigl(\frac{d}{b} + 1\bigr) \frac{d}{b} = \frac{d^2}{2 b} + \frac{d}{2}$ and $3 q \cdot 2^b \le 3 \bigl(\frac{d}{b} + 1\bigr) 2^b$, proving
$$\operatorname{EC}(\mathcal{C}_{f, b}) \;\le\; \frac{d^2}{2 b} + \frac{3 d \cdot 2^b}{b} + 3 \cdot 2^b + \frac{3 d}{2} + b. \qquad \square \tag{3}$$

---

### 3.4. Structural Properties of $\mathcal{C}_{f, b}$ (Optional Strict-Convention Checks)

For completeness, $\mathcal{C}_{f, b}$ satisfies every auxiliary convention in the energy-complexity literature without changing the energy bound:
1. **No parallel edges (simple DAG):** Every $\wedge_2$-gate receives two distinct incoming wires: in Stage 0 and Step 3a, Lemma 2 guarantees no variable is repeated along a root-to-leaf path, so $\operatorname{var}(s') \neq \operatorname{var}(\varepsilon)$ (hence $p_{s'} \notin \{g^\neg_{\operatorname{var}(s')}, x_{\operatorname{var}(s')}\}$) and $\operatorname{var}(u \sigma') \neq \operatorname{var}(\varepsilon)$ (hence $q^{(r)}_{u, \sigma'} \neq x_{\operatorname{var}(u \sigma')}$); in Step 3b, $a^{(r)}_2 = \bar{w}^{(r)}_1 \neq \bar{w}^{(r)}_2$, while for $t \ge 4$, $a^{(r)}_{t-1}$ is an $\wedge_2$-gate and $\bar{w}^{(r)}_{t-1}$ is a $\neg$-gate; $\ell^{(r)}_{u, t}$ combines a Step 3b wire with a Step 3a (or earlier) wire; and Step 3c combines a Stage $r - 1$ wire with a Stage $r$ Step 3b wire. All $\vee_2$-gates sit inside $\operatorname{ORtree}$ calls on pairwise distinct leaves (Lemma 1).
2. **Remark 1 of Sun et al. (`ms.tex`, lines 230–233):** Every $\neg$-gate takes a non-$\neg$ incoming gate (an input gate $x_i$ in Stage 0; a $\vee_2$-gate $w^{(r)}_t$ in Stage $r \ge 1$), and no two $\neg$-gates share the same incoming gate (since Stage 0 creates one $g^\neg_i$ per distinct $i \in U_0$, and the $w^{(r)}_t$ are pairwise distinct across all $(r, t)$).
3. **Inner output gate and dead-gate pruning:** Deleting all inner gates that have no directed path to $g_{\mathrm{out}}$ leaves a valid circuit computing $f$ in which every inner gate reaches $g_{\mathrm{out}}$, $g_{\mathrm{out}}$ is the unique gate of out-degree $0$ (among remaining inner gates), and $\operatorname{EC}(\mathcal{C}, x)$ can only decrease. For every $d \ge 2$, $g_{\mathrm{out}}$ is an inner gate (the fresh root $\vee_2$-gate of Stage 4 if $|L_1| \ge 2$; a fresh $\wedge_2$-gate of Stage $q - 1$ if $|L_1| = 1$, since $b_0 \ge 2$ when $q = 1$, and Step 3c creates fresh $\wedge_2$-gates when $q \ge 2$).
4. **Circuit size:** Stage 0 adds at most $(2^{b_0} - 1) + (2^{b_0 + 1} - 4) < 3 \cdot 2^{b_0}$ inner gates; Stage $r \ge 1$ (writing $K := 2^k$ and $M := 2^{b_r}$, with $K \ge M$ since $k = r b \ge b \ge b_r$) adds $K(M - 1) + (M - 1) + (M - 2) + K(M - 2) + (M - 1)(K - 1) + K M = 4 K M - 4 K + M - 2 < 4 \cdot 2^{k + b_r}$ inner gates; Stage 4 adds $|L_1| - 1 \le 2^d - 2$ inner gates. Since $1 \le k_1 < k_2 < \dots < k_q = d$, total inner-gate count is at most $4 \sum_{j=1}^d 2^j + 2^d = 9 \cdot 2^d - 8 < 9 \cdot 2^d = O(2^d)$, matching Theorem 1's asymptotic size.

---

## 4. Parameter Choices and Resolution of Open Problem 2

### Theorem 2 (Subquadratic Energy Complexity in Terms of $\operatorname{D}(f)$)
Let $f : \{0, 1\}^m \to \{0, 1\}$ be any Boolean function and set $d := \operatorname{D}(f)$.
1. **(Universal explicit bound, $d \ge 2$):** If $d \ge 2$, then
   $$\operatorname{EC}(f) \;\le\; \frac{13\, d^2}{\log_2 d}.$$
2. **(Sharp leading constant, $d \ge 16$):** If $d \ge 16$, then
   $$\operatorname{EC}(f) \;\le\; \frac{d^2}{2 \log_2 d} \;+\; \frac{d^2\bigl(3 \log_2 \log_2 d + 41\bigr)}{(\log_2 d)^2} \;=\; \left(\frac{1}{2} + O\!\left(\frac{\log \log d}{\log d}\right)\right)\frac{d^2}{\log_2 d}.$$
3. *(Degenerate cases $d \in \{0, 1\}$: if $d = 0$, $f \equiv 0$ is computed by $x_1 \wedge \neg x_1$ with energy $1$ and $f \equiv 1$ by $x_1 \vee \neg x_1$ with energy $2$ [or $0$ if constants are allowed as input gates]; if $d = 1$, $f(x) = \neg x_i$ has energy $1$, and $f(x) = x_i$ has energy $0$ [or $2$ via $x_i \wedge (x_i \vee \neg x_i)$ if a simple-DAG inner output gate is required].)*

*Proof.* First note two elementary inequalities for all integers $t \ge 1$:
- $t < 2^t$ (true for $t = 1$ since $1 < 2$; if $t < 2^t$ then $t + 1 \le 2t < 2^{t+1}$).
- $t^2 \le 2^t$ for all real $t \ge 4$, and in particular for all integers $t \ge 4$ (at $t = 4$, $16 = 16$; for real $t \ge 4$, $\frac{d}{dt}(t \ln 2 - 2 \ln t) = \ln 2 - \frac{2}{t} \ge \ln 2 - \frac{1}{2} > 0$, since $e < 4 \implies \ln 2 > \frac{1}{2}$).

**Part 1 ($d \ge 2$).** Choose $b := \lfloor \log_2 d \rfloor$. Then $2^b \le d < 2^{b+1}$, so $b \ge 1$ (since $d \ge 2$) and $b < 2^b \le d$. Moreover, $2b > \log_2 d$: for $d \in \{2, 3\}$, $b = 1$ and $2^{2b} = 4 > d$; for $d \ge 4$, $2^b > d / 2$, so $2^{2b} > d^2 / 4 = d \cdot (d / 4) \ge d$. Hence $\frac{1}{b} < \frac{2}{\log_2 d}$. Also $\log_2 d < d$ (since $d < 2^d$), so $d < \frac{d^2}{\log_2 d}$. Substituting these bounds into (3) (note $d \ge 2 \implies f$ is non-constant):
$$\begin{aligned}
\operatorname{EC}(f)
&\;\le\; \frac{d^2}{2 b} + \frac{3 d \cdot d}{b} + 3 d + \frac{3 d}{2} + d
\;=\; \frac{7 d^2}{2 b} + \frac{11}{2} d \\
&\;\le\; \frac{7 d^2}{\log_2 d} + \frac{11\, d^2}{2 \log_2 d}
\;=\; \frac{25\, d^2}{2 \log_2 d}
\;<\; \frac{13\, d^2}{\log_2 d}.
\end{aligned}$$

**Part 2 ($d \ge 16$).** Let $L := \lfloor \log_2 d \rfloor \ge 4$ and $R := \lceil \log_2 L \rceil$, and set $b := L - R$.
- *Admissibility ($2 \le b \le d$):* For every integer $L \ge 4$, we have $2^{L - 2} \ge L$ (for $L = 4$, $4 = 4$; if $2^{L-2} \ge L$ then $2^{L-1} \ge 2L > L + 1$), so $R = \lceil \log_2 L \rceil \le L - 2$, giving $b = L - R \ge 2$. Clearly $b < L \le \log_2 d < d$.
- *Upper bound on $2^b$:* Since $2^L \le d$ and $2^R \ge L$, we have $2^b = 2^L / 2^R \le d / L$.
- *Lower bounds on $L$ and $b$:* From Part 1, $L > \frac{1}{2} \log_2 d$. Since $L \ge 4$, we have $L^2 \le 2^L$, i.e. $\log_2 L \le L / 2$, so $R = \lceil \log_2 L \rceil < \log_2 L + 1 \le \frac{L}{2} + 1$. Since $R$ is an integer, this implies $R \le \frac{L + 1}{2}$ (if $L$ is even, $R < \frac{L}{2} + 1 \in \mathbb{Z} \implies R \le \frac{L}{2}$; if $L$ is odd, $\frac{L+1}{2} \in \mathbb{Z}$ and $R < \frac{L+1}{2} + \frac{1}{2} \implies R \le \frac{L+1}{2}$). Therefore
  $$b = L - R \ge \frac{L - 1}{2} \ge \frac{3}{8} L > \frac{3}{16} \log_2 d,$$
  where $\frac{L - 1}{2} \ge \frac{3}{8} L \iff 2L \ge 8$ holds since $L \ge 4$. Furthermore, since $L > \log_2 d - 1$ and $R < \log_2 L + 1 \le \log_2 \log_2 d + 1$, we have
  $$0 \;<\; \log_2 d - b \;<\; \log_2 \log_2 d + 2.$$
- *Bounding each term of (3):*
  1. For the first term:
     $$\frac{d^2}{2 b} - \frac{d^2}{2 \log_2 d} \;=\; \frac{d^2 (\log_2 d - b)}{2 b \log_2 d} \;\le\; \frac{d^2 (\log_2 \log_2 d + 2)}{2 \cdot \frac{3}{16} (\log_2 d)^2} \;=\; \frac{8\, d^2 (\log_2 \log_2 d + 2)}{3 (\log_2 d)^2}.$$
  2. For the second term (using $2^b \le d / L$, $b > \frac{3}{16} \log_2 d$, and $L > \frac{1}{2} \log_2 d$):
     $$\frac{3 d \cdot 2^b}{b} \;\le\; \frac{3 d^2}{b L} \;<\; \frac{3 d^2}{\frac{3}{16} \log_2 d \cdot \frac{1}{2} \log_2 d} \;=\; \frac{32\, d^2}{(\log_2 d)^2}.$$
  3. For the remaining terms (using $2^b \le d / L \le d / 4$ and $b < d$):
     $$3 \cdot 2^b + \frac{3 d}{2} + b \;<\; \frac{3 d}{4} + \frac{3 d}{2} + d \;=\; \frac{13}{4} d.$$
     Setting $t := \log_2 d \ge 4$, the inequality $t^2 \le 2^t$ gives $(\log_2 d)^2 \le d$, so $\frac{13}{4} d \le \frac{13\, d^2}{4 (\log_2 d)^2}$.

  Summing these three bounds and noting $\frac{8}{3} < 3$ and $\frac{16}{3} + 32 + \frac{13}{4} = \frac{487}{12} < 41$ gives
  $$\operatorname{EC}(f) \;\le\; \frac{d^2}{2 \log_2 d} + \frac{d^2\bigl(3 \log_2 \log_2 d + 41\bigr)}{(\log_2 d)^2}.$$

**Part 3 ($d \in \{0, 1\}$).** Direct inspection: $\operatorname{EC}(x_1 \wedge \neg x_1) = 1$ (attained at $x_1 = 0$); $\operatorname{EC}(x_1 \vee \neg x_1) = 2$ (attained at $x_1 = 0$); $\operatorname{EC}(\neg x_i) = 1$ (attained at $x_i = 0$); and $x_i \wedge (x_i \vee \neg x_i)$ has $3$ inner gates with $\neg x_i = 0$ when $x_i = 1$ (energy $2$) and $\wedge = 0$ when $x_i = 0$ (energy $2$). $\square$

### Corollary (Resolution of Open Problem 2 of `arXiv:1810.03811v2`)
1. The upper bound $\operatorname{EC}(f) = O(\operatorname{D}(f)^2)$ is **not tight**: $\operatorname{EC}(f) = O\!\left(\operatorname{D}(f)^2 / \log \operatorname{D}(f)\right) = o(\operatorname{D}(f)^2)$ for all Boolean functions $f$.
2. For every integer $n \ge 2$ and every $h \in \mathcal{H}_n$, we have $\operatorname{D}(h) = n$ and
   $$\operatorname{EC}(h) \;\le\; \frac{13\, n^2}{\log_2 n},$$
   and for $n \ge 16$, $\operatorname{EC}(h) \le \bigl(\frac{1}{2} + o(1)\bigr) \frac{n^2}{\log_2 n} = o(n^2)$, refuting the conjecture that $\operatorname{EC}(h) = \Theta(n^2)$ for all $h \in \mathcal{H}_n$.

*Proof.* Part 1 is immediate from Theorem 2. For Part 2, by definition every $h \in \mathcal{H}_n$ has a depth-$n$ decision tree, so $\operatorname{D}(h) \le n$; conversely, any decision tree of depth at most $n - 1$ has at most $2^{n-1} - 1 < 2^n - 1$ internal nodes and therefore queries at most $2^{n-1} - 1$ distinct variables, contradicting that $h$ is non-degenerated on $2^n - 1$ variables. Thus $\operatorname{D}(h) = n$, and Theorem 2 applies directly. $\square$

---

## 5. Remarks & Remaining Open Direction

- **Concrete crossover:** Even for the exact unsimplified sum $B(d, b) := (2^{b_0} + b_0 - 2) + \sum_{r=1}^{q-1}(k_r + 3 \cdot 2^{b_r} - 3) + d$ in Theorem 1, $B(32, 3) = 404 < 512 = 32^2 / 2$, and for $h_4 \in \mathcal{H}_4$ the explicit $b = 2$ circuit already strictly improves on $b = 1$ ($\operatorname{EC}(\mathcal{C}_{h_4, 2}) = 15 < 16 = \operatorname{EC}(\mathcal{C}_{h_4, 1})$). (Note: the Stage $r$ energy bound can even be tightened from $k + 3M - 3$ to $k + 2M - 2$ by observing that at most $M - t^*$ gates in Step 3a and $\max(0, t^* - 2)$ gates $a^{(r)}_t$ in Step 3b fire simultaneously; this leaves the leading term $\frac{d^2}{2 \log_2 d}$ unchanged, so we kept the simpler $k + 3M - 3$ bound above.)
- **Negation count & depth:** With $b = L - R$, the number of $\neg$-gates is at most $q \cdot 2^b = O(d^2 / (\log d)^2)$, and the circuit depth is $O(d^3 / (\log d)^2)$ (each of the $q$ stages chains $M - 1$ depth-$k$ $\operatorname{OR}_{2^k}$ trees in series). (Note that by Lemma 5 of Sun et al., this block-scanning family cannot improve beyond $\Theta(d^2 / \log d)$ because $\frac{d}{b} \cdot 2^b + \frac{d^2}{2b} = \Omega(d^2 / \log d)$ for every $b \ge 1$.)
- **Remaining gap:** Determining the exact worst-case growth of $\max_{\operatorname{D}(f) = d} \operatorname{EC}(f)$ (equivalently $\operatorname{EC}(\mathcal{H}_d)$ up to a factor of $2$) between $\Omega(d)$ (e.g., $\operatorname{EC}(\operatorname{AND}_d) = \Theta(d)$, and $\operatorname{EC}(\mathcal{H}_d) = \Omega(\log_2(2^d - 1)) = \Omega(d)$) and our new upper bound $\bigl(\frac{1}{2} + o(1)\bigr) \frac{d^2}{\log_2 d}$ remains open.
