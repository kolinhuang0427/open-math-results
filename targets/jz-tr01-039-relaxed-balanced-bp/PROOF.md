# Collapse of $k$-Set Redundant $\Delta$-Balanced Branching Programs (`ECCC TR01-039`, §4.3)

## Executive Summary

In *"On Uncertainty versus Size in Branching Programs"* (`ECCC TR01-039`, 2001; rev. 2002; *Theor. Comput. Sci.* 290(3):1851–1867, 2003), Stasys Jukna and Stanislav Žák introduced **$\Delta$-balanced branching programs** (Definition 4.1, p. 9) and proved exponential lower bounds ($2^{k_{\mathrm{stab}} - 2\Delta}$, Theorem 4.7) for strongly stable Boolean functions such as $\mathrm{Clique}_{n, \sqrt{n}}$ and the pointer function $\pi_n(X)$. In **Section 4.3 (p. 15)**, observing that requiring a *single* bit $i \in [n]$ to be redundant along every branch of each splitting tree $T$ is overly restrictive, they posed the problem of proving lower bounds for the **$k$-set redundant relaxation** (already for $k = |I| = 2$):

> *"It would be interesting to prove lower bounds for balanced b.p. with this condition relaxed into something like: there is a set $I$ of $|I| \le k$ bits such that every branch of $T$ has a test on $x_i$ for at least one $i \in I$ and for every input $a \in \{0,1\}^n$ reaching this test from the root of $T$, $T(a_{i\to 0}) = T(a_{i\to 1})$. It is easy to show (see, e.g., [13]) that such a relaxation leads to a properly stronger class of b.p. even for $|I| = 2$: the pointer function $\pi_n(X)$ can then be computed by a balanced b.p. of size $O(n^2)$."*

We resolve this open problem in the **negative** by proving that the relaxation does not merely enlarge the class to capture $\pi_n(X)$: **for every $k \ge 2$ and every $\Delta > 0$ (all the way down to $\Delta \ge 2^{1 - \lfloor n/2 \rfloor}$), the class of $k$-set redundant $\Delta$-balanced branching programs collapses completely to unrestricted branching programs.** This holds **both** under the exact literal wording of `TR01-039` Definition 4.1 + §4.3 **and** under the strictest possible strengthening requiring program-consistent §3.2 splitting trees and exact full-node reachability (as in Proposition 4.3):

1. **Theorem 1 (Exact Collapse under Literal `TR01-039` Definition 4.1 + §4.3).**
   Let $n \ge 2$, $k \ge 2$, and $f : \{0,1\}^n \to \{0,1\}$ be *any* Boolean function with unrestricted branching program size $\mathrm{BP}(f)$.
   - For every $\Delta \ge 1$, *every* unrestricted branching program $P$ computing $f$ is already a $k$-set redundant $\Delta$-balanced branching program (with a single class $A = F$ of size $2^{n-1}$ distributed to the source of $P$, a strictly **$0$-balanced** splitting tree $T$ of uniform depth $n - 1$, and redundant set $I = \{1, 2\}$). Hence
     $$\mathrm{BBP}_{k, \Delta}(f) = \mathrm{BP}(f).$$
   - For every $0 < \Delta < 1$ with $t := \lceil \log_2(2/\Delta) \rceil \le \lfloor n/2 \rfloor$ (i.e., $\Delta \ge 2^{1 - \lfloor n/2 \rfloor}$),
     $$\mathrm{BP}(f) \le \mathrm{BBP}_{k, \Delta}(f) \le \mathrm{BP}(f) + 2^t - 2 < \mathrm{BP}(f) + \frac{4}{\Delta},$$
     using $2^t - 1$ pairwise disjoint classes, every splitting tree strictly **$0$-balanced** and $2$-set redundant.

2. **Theorem 2 (Strict Program-Consistent + Full-Node-Reachability Collapse for $\Delta \ge 1$).**
   Strengthen Definition 4.1 + §4.3 to the strict model $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f)$ by requiring simultaneously that:
   - (a) for every class $F_j$ distributed to a node $v_j$, the splitting tree $T_j$ is a *splitting tree for $F_j$ at $v_j$ within $P$* (extending the §3.1 canonical decision tree $T_{F_j, v_j}$ verbatim as in §3.2, p. 5);
   - (b) $F_j = \{a \in \{0,1\}^n : a \text{ reaches } v_j \text{ in } P\}$ is the *exact full set* of all inputs reaching $v_j$ (as in Proposition 4.3, p. 11; in particular, closed under computation paths); and
   - (c) $P$ has strictly two sinks (labeled $0$ and $1$) and no non-sink nodes graph-unreachable from the source.

   Even under this strict model, for every $n \ge 2$, every Boolean function $f : \{0,1\}^n \to \{0,1\}$, every $k \ge 2$, and every $\Delta \ge 1$:
   - If $f$ is non-constant,
     $$\mathrm{BP}(f) \le \mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le 10 \cdot \mathrm{BP}(f) - 14 < 10 \cdot \mathrm{BP}(f).$$
   - If $f$ is constant, $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le 3$ (even for $\Delta = 0, k = 1$).

3. **Theorem 3 (Strict Program-Consistent + Full-Node-Reachability Collapse for All $\Delta > 0$).**
   For every $n \ge 2$, every non-constant Boolean function $f : \{0,1\}^n \to \{0,1\}$, every $k \ge 2$, and every $\Delta \in [2^{1 - \lfloor n/2 \rfloor}, 1]$, setting $t := \lceil \log_2(2/\Delta) \rceil \in \{1, \dots, \lfloor n/2 \rfloor\}$:
   $$\mathrm{BP}(f) \le \mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le \big(6 \cdot 4^t - 9 \cdot 2^t + 4\big) \cdot \mathrm{BP}(f) - 11 < \frac{96}{\Delta^2} \cdot \mathrm{BP}(f),$$
   where every splitting tree $T_\sigma$ is strictly **$0$-balanced** ($d_{\mathrm{ave}}(T_\sigma) = d_{\min}(T_\sigma)$) with $|I_\sigma| = 2$ (and for constant $f$, $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le 3$ even at $\Delta = 0, k = 1$).

4. **Corollary (Barrier to Lower Bounds and Equivalence with $\mathrm{L/poly}$).**
   - For every $k \ge 2$ and every $\Delta = \Delta(n) \ge 1/\mathrm{poly}(n)$ (in particular, every constant $\Delta > 0$ and every $\Delta \ge 1$), the class of Boolean function families computable by polynomial-size $k$-set redundant $\Delta$-balanced branching programs (in both the literal and strict models) **coincides with $\mathrm{L/poly}$**.
   - Any size lower bound $S(n)$ for $k$-set redundant $\Delta$-balanced branching programs ($k \ge 2$, $\Delta = \Omega(1)$) on an explicit Boolean function $f_n$ immediately yields an $\Omega(S(n))$ lower bound for **unrestricted branching programs** on $f_n$. Thus proving any $\omega(n^2/\log^2 n)$ lower bound breaks Nechiporuk's 1966 barrier, and proving any super-polynomial lower bound on an explicit function in $\mathrm{P}$ (or $\mathrm{NP}$, such as $\mathrm{Clique}_{n, \sqrt{n}}$) separates $\mathrm{P}$ (resp. $\mathrm{NP}$) from $\mathrm{L/poly}$.
   - No analogue of the short-branch lemma (Theorem 4.7, $d_{\min}(T) \le n - k_{\mathrm{stab}}$) can exist for $k \ge 2$: *every* Boolean function $f : \{0,1\}^n \to \{0,1\}$ has a $2$-set redundant $0$-balanced splitting tree of uniform depth $n - 1$ on a set $F$ of size $2^{n-1}$.

The proof rests on an elementary **3-point Pigeonhole Majority-XOR decomposition** on pairs of variables, which simultaneously gives a $2$-set redundant $0$-balanced slice $F_\sigma$ (on which $f$ reduces to a majority of three restrictions independent of the pair) and a clean $\mathbb{F}_2$-linear recurrence ($f_{\sigma Q} = f_\sigma(0,0,\cdot) \oplus f_\sigma(0,1,\cdot) \oplus f_\sigma(1,0,\cdot)$) keeping recursive branching-program blowup bounded by $O(4^t) = O(1/\Delta^2)$.

The sole parameter corner outside Theorems 1–3 is the exact zero-deviation case $\Delta = 0, k = 2$ (where $A = \{0,1\}^n$ must be partitioned completely with zero unallocated inputs and $0$-balanced trees), which we discuss explicitly in Section 5.

---

## 1. Exact Definitions from `TR01-039`

We follow the exact notation and terminology of `ECCC TR01-039` (§§2–4, pp. 3–15), using 1-indexed variables $x_1, \dots, x_n$ (matching `TR01-039`; in `verify.py`, variables are 0-indexed $0, \dots, n-1$).

- **Branching program (§2, p. 3):** A branching program (b.p.) $P = (V, E)$ on $n$ variables is a directed acyclic graph with one source and two or more sinks (out-degree $0$ nodes), labeled $0$ and $1$. Each non-sink node has out-degree $2$, is labeled by a variable $x_i$ ($i \in [n]$), and its two outgoing edges are labeled "$x_i = 0$" and "$x_i = 1$". Its size is $\mathrm{size}(P) := |V|$. On an input $a \in \{0,1\}^n$, the computation $\mathrm{comp}_P(a)$ starts at the source, follows at each node labeled $x_i$ the edge labeled $x_i = a_i$, and ends at a sink whose label is denoted $P(a)$. We say $a$ *reaches* node $v$ if $v \in \mathrm{comp}_P(a)$. Program $P$ *computes* $f : \{0,1\}^n \to \{0,1\}$ if $P(a) = f(a)$ for all $a \in \{0,1\}^n$. Denote by $\mathrm{BP}(f)$ the minimum size of an unrestricted b.p. computing $f$.
  - *Sink normalization:* Merging all $0$-sinks into a single $0$-sink $\mathsf{sink}_0$ and all $1$-sinks into a single $1$-sink $\mathsf{sink}_1$ preserves the computed function and never increases $\mathrm{size}(P)$. Hence any b.p. $P$ of size $L = \mathrm{BP}(f)$ (with both a $0$-sink and a $1$-sink as required by §2) has $s \le L - 2$ non-sink nodes; if $f$ is non-constant, then $s \ge 1$ and $L \ge 3$.

- **Decision trees and average depth (§2, §3.3, pp. 3, 5–6):** A *decision tree* $T$ is a branching program whose underlying graph is a tree. A *branch* $p$ is a path from the root to a leaf, with length $|p|$ equal to the number of edges in $p$. Writing $|T|$ for the number of leaves, the minimum and average depths are
  $$d_{\min}(T) := \min_{p \in T} |p|, \qquad d_{\mathrm{ave}}(T) := \frac{1}{|T|} \sum_{p \in T} |p|.$$

- **Canonical decision tree (§3.1, p. 4) and splitting trees (§3.2, p. 5; §3.4, p. 7):**
  - Let $F \subseteq \{0,1\}^n$ be a set of inputs reaching node $v$ of $P$. The *canonical decision tree* $T_{F, v}$ for $F$ at $v$ within $P$ is constructed by unfolding $P$ into a tree rooted at $v$, executing all computations from $v$ on inputs in $F$, deleting all nodes (and subtrees) reached by no input in $F$, and contracting every non-branching edge $(u_1, u_2)$ (where $(u_1, u_2)$ is the unique remaining edge leaving $u_1$, identifying $u_2$ with $u_1$).
  - A *splitting tree for $F$ at node $v$ within program $P$* (§3.2, p. 5) is obtained from $T_{F, v}$ by attaching at each leaf $p$ of $T_{F, v}$ reached by $|F_p| > 1$ inputs from $F$ a decision tree testing remaining (not tested along $p$) bits until every leaf of the extended tree $T$ is reached by **exactly one** input from $F$, labeling every new leaf under $p$ by the label of $p$.
  - More generally, an (abstract) *splitting tree for $F$* (§3.4, p. 7) is any decision tree $T$ each leaf of which is reached by **exactly one** input from $F$ (and possibly several inputs outside $F$). Note that every splitting tree $T$ is automatically read-once along every branch: if a branch tested a variable $x_j$ twice, the inconsistent child of the second test would contain a leaf reached by $0$ inputs from $\{0,1\}^n$, hence $0$ inputs from $F$, contradiction.

- **Distributions, balance, respect, and $k$-set redundancy (§3.4, p. 7; §4, p. 9; §4.3, p. 15):**
  - A *distribution* of $A \subseteq \{0,1\}^n$ within $P$ stops $\mathrm{comp}_P(a)$ for each $a \in A$ at some node of $P$, partitioning $A$ into pairwise disjoint classes $F_1, \dots, F_r$ ($r \le \mathrm{size}(P)$), where class $F_j$ consists of inputs from $A$ stopped at a node $v_j$ (which every $a \in F_j$ must reach).
  - For a real parameter $\Delta \ge 0$, a decision tree $T$ is *$\Delta$-balanced* if $d_{\mathrm{ave}}(T) \le \Delta + d_{\min}(T)$. (When $d_{\mathrm{ave}}(T) = d_{\min}(T)$, $T$ is **$0$-balanced**, hence $\Delta$-balanced for every $\Delta \ge 0$.)
  - $T$ *respects* $f$ on $F$ if $T(a) = f(a)$ for all $a \in F$.
  - For an integer $k \ge 1$, we say $T$ satisfies the **$k$-set redundancy condition** (`TR01-039` §4.3, p. 15) if there exists a set $I \subseteq [n]$ of size $|I| \le k$ such that every branch $p$ of $T$ contains a test node $u$ labeled by $x_i$ for *at least one* $i \in I$, and for every input $a \in \{0,1\}^n$ reaching node $u$ from the root of $T$,
    $$T(a_{i \to 0}) = T(a_{i \to 1}),$$
    where $a_{i \to \epsilon}$ denotes $a$ with its $i$-th bit replaced by $\epsilon$.

- **Literal vs. strict $k$-set redundant $\Delta$-balanced branching programs:**
  - **Literal model (`TR01-039` Def. 4.1 + §4.3 verbatim):** A branching program $P$ computing $f$ is *$k$-set redundant $\Delta$-balanced* if there exist $A \subseteq \{0,1\}^n$ with $|A| \ge 2^{n - \Delta}$ and a distribution of $A$ among the nodes of $P$ such that for every class $F$ with $|F| \ge 2$, there exists a $\Delta$-balanced splitting tree $T$ for $F$ that respects $f$ on $F$ and satisfies the $k$-set redundancy condition. Denote by $\mathrm{BBP}_{k, \Delta}(f)$ the minimum size of such a program.
  - **Strict model:** We call $P$ *strictly $k$-set redundant $\Delta$-balanced* if in addition: (a) for each class $F_j$ at node $v_j$, $T_j$ is a splitting tree for $F_j$ at $v_j$ *within program $P$* (§3.2, extending $T_{F_j, v_j}$); (b) $F_j = \{a \in \{0,1\}^n : a \text{ reaches } v_j \text{ in } P\}$ is the *exact* set of all inputs reaching $v_j$; and (c) $P$ has strictly two sinks ($\mathsf{sink}_0, \mathsf{sink}_1$) and no non-sink nodes graph-unreachable from the source. Denote by $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f)$ the minimum size of such a program.

Clearly $\mathrm{BP}(f) \le \mathrm{BBP}_{k, \Delta}(f) \le \mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f)$ for all $f, k, \Delta$.

---

## 2. Core Combinatorial Engine: The 3-Point Pigeonhole Majority-XOR Decomposition

The phase transition between $k = 1$ (exponential lower bounds for strongly stable functions) and $k = 2$ (complete collapse) comes down to a single elementary observation on a 2-bit fiber $\{0, 1\}^2$.

**Lemma 1 (3-Point Pigeonhole Majority-XOR Decomposition).**
*For every Boolean function $h : \{0, 1\}^2 \to \{0, 1\}$, writing $b_{00} := h(0, 0)$, $b_{01} := h(0, 1)$, and $b_{10} := h(1, 0)$, define a partition $\{0, 1\}^2 = S^F \sqcup S^C \sqcup S^Q$ and a coordinate index $\iota \in \{1, 2\}$ by setting $S^C := \{(1, 1)\}$ and:*
1. *If $b_{00} = b_{01}$ (Case 1): $S^F := \{(0, 0), (0, 1)\}$, $S^Q := \{(1, 0)\}$, $\iota := 2$.*
2. *If $b_{00} \ne b_{01}$ and $b_{10} = b_{00}$ (Case 2a): $S^F := \{(0, 0), (1, 0)\}$, $S^Q := \{(0, 1)\}$, $\iota := 1$.*
3. *If $b_{00} \ne b_{01}$ and $b_{10} = b_{01}$ (Case 2b): $S^F := \{(0, 1), (1, 0)\}$, $S^Q := \{(0, 0)\}$, $\iota := 1$.*

*Then:*
- *(i) $|S^F| = 2$, $|S^C| = |S^Q| = 1$, and the three cases are mutually exclusive and exhaustive.*
- *(ii) The two elements of $S^F$ take opposite values ($0$ and $1$) on coordinate $\iota \in \{1, 2\}$.*
- *(iii) For both $(u, v) \in S^F$,*
  $$h(u, v) = \mathrm{MAJ}(b_{00}, b_{01}, b_{10}).$$
- *(iv) For the unique element $q \in S^Q$,*
  $$h(q) = b_{00} \oplus b_{01} \oplus b_{10}.$$

**Proof.** Since $b_{00}, b_{01}, b_{10} \in \{0, 1\}$, if $b_{00} \ne b_{01}$ then $\{b_{00}, b_{01}\} = \{0, 1\}$, so $b_{10}$ equals exactly one of $b_{00}$ or $b_{01}$. Thus Cases 1, 2a, 2b partition all $8$ triples $(b_{00}, b_{01}, b_{10}) \in \{0, 1\}^3$, and in each case $S^F \sqcup S^Q = \{(0,0), (0,1), (1,0)\}$, proving (i).

Checking (ii), (iii), and (iv) case by case:
- **Case 1 ($b_{00} = b_{01}$):** $S^F = \{(0,0), (0,1)\}$ differs on coordinate $\iota = 2$. Both points have value $b_{00} = b_{01} = \mathrm{MAJ}(b_{00}, b_{00}, b_{10})$. The remaining point $q = (1, 0)$ has $h(q) = b_{10} = 0 \oplus b_{10} = b_{00} \oplus b_{01} \oplus b_{10}$.
- **Case 2a ($b_{00} \ne b_{01}, b_{10} = b_{00}$):** $S^F = \{(0,0), (1,0)\}$ differs on coordinate $\iota = 1$. Both points have value $b_{00} = b_{10} = \mathrm{MAJ}(b_{00}, 1-b_{00}, b_{00})$. The remaining point $q = (0, 1)$ has $h(q) = b_{01} = b_{00} \oplus b_{01} \oplus b_{00} = b_{00} \oplus b_{01} \oplus b_{10}$.
- **Case 2b ($b_{00} \ne b_{01}, b_{10} = b_{01}$):** $S^F = \{(0,1), (1,0)\}$ differs on coordinate $\iota = 1$. Both points have value $b_{01} = b_{10} = \mathrm{MAJ}(1-b_{01}, b_{01}, b_{01})$. The remaining point $q = (0, 0)$ has $h(q) = b_{00} = b_{00} \oplus b_{01} \oplus b_{01} = b_{00} \oplus b_{01} \oplus b_{10}$. $\blacksquare$

**Why $k = 1$ resists while $k = 2$ collapses.** At $k = 1$, a fiber along a single variable $x_i$ has only $2$ points, so if $f(0, y) \ne f(1, y)$ (as forced at every strong-stability witness), no monochromatic pair exists. At $k = 2$, every 2-bit fiber has $4$ points, and already among the $3$ points $\{(0,0), (0,1), (1,0)\}$ the Pigeonhole Principle forces a monochromatic pair $S^F$ differing on one of the two bits $\{1, 2\}$, while simultaneously isolating the untouched subcube coordinate $(1, 1)$ and expressing the leftover point $q$ linearly over $\mathbb{F}_2$.

---

## 3. Recursive $C/Q/F$ Decomposition and Proof of Theorem 1

Let $n \ge 2$, let $f : \{0,1\}^n \to \{0,1\}$ be any Boolean function, and let $t \in \{1, 2, \dots, \lfloor n/2 \rfloor\}$. Group the first $2t$ variables into $t$ disjoint pairs
$$I_r := \{2r - 1,\, 2r\} \qquad (r = 1, \dots, t).$$

For each depth $d \in \{0, 1, \dots, t\}$ and each string $\sigma = (\sigma_1, \dots, \sigma_d) \in \{C, Q\}^d$, we inductively define a subset $R_\sigma \subseteq \{0,1\}^n$ of size $2^{n - 2d}$, a bijection $\Phi_\sigma : \{0,1\}^{n - 2d} \to R_\sigma$ of the form
$$\Phi_\sigma(z) = \big(\psi_\sigma(z),\, z\big) \qquad \text{for } z = (x_{2d+1}, \dots, x_n) \in \{0,1\}^{n - 2d}$$
(where $\psi_\sigma(z) \in \{0,1\}^{2d}$ fills the first $2d$ coordinates), and the induced function $f_\sigma : \{0,1\}^{n - 2d} \to \{0,1\}$ given by $f_\sigma(z) := f(\Phi_\sigma(z))$.

- **Base ($d = 0$, empty string $\varepsilon$):** $R_\varepsilon := \{0,1\}^n$, $\Phi_\varepsilon(z) := z$, and $f_\varepsilon(z) := f(z)$.
- **Step ($d \to d+1$, for $0 \le d \le t - 1$ and $\sigma \in \{C, Q\}^d$):**
  Write $z = (u, v, w)$ with $u = x_{2d+1}, v = x_{2d+2} \in \{0,1\}$ and $w = (x_{2d+3}, \dots, x_n) \in \{0,1\}^{n - 2d - 2}$. For each $w \in \{0,1\}^{n - 2d - 2}$, apply Lemma 1 to the 2-bit function $h_{\sigma, w}(u, v) := f_\sigma(u, v, w)$ to obtain the partition $\{0,1\}^2 = S^F_\sigma(w) \sqcup \{(1, 1)\} \sqcup \{q_\sigma(w)\}$ and coordinate index $\iota_\sigma(w) \in \{1, 2\}$; set
  $$i_\sigma(w) := 2d + \iota_\sigma(w) \in I_{d+1} = \{2d + 1,\, 2d + 2\},$$
  $$v_\sigma(w) := \mathrm{MAJ}\big(f_\sigma(0, 0, w),\, f_\sigma(0, 1, w),\, f_\sigma(1, 0, w)\big).$$
  Define the three disjoint subsets partitioning $R_\sigma = F_\sigma \sqcup R_{\sigma C} \sqcup R_{\sigma Q}$:
  $$F_\sigma := \big\{\Phi_\sigma(u, v, w) : w \in \{0,1\}^{n - 2d - 2},\, (u, v) \in S^F_\sigma(w)\big\},$$
  $$R_{\sigma C} := \big\{\Phi_\sigma(1, 1, w) : w \in \{0,1\}^{n - 2d - 2}\big\}, \qquad \Phi_{\sigma C}(w) := \Phi_\sigma(1, 1, w),$$
  $$R_{\sigma Q} := \big\{\Phi_\sigma(q_\sigma(w), w) : w \in \{0,1\}^{n - 2d - 2}\big\}, \qquad \Phi_{\sigma Q}(w) := \Phi_\sigma(q_\sigma(w), w).$$

Because $\Phi_\sigma$ is a bijection preserving the last $n - 2d$ coordinates, $\Phi_{\sigma C}$ and $\Phi_{\sigma Q}$ are bijections onto $R_{\sigma C}$ and $R_{\sigma Q}$ preserving the last $n - 2d - 2$ coordinates, and the cardinalities are
$$|F_\sigma| = 2 \cdot 2^{n - 2d - 2} = 2^{n - 2d - 1}, \qquad |R_{\sigma C}| = |R_{\sigma Q}| = 2^{n - 2d - 2}.$$
In particular, since $d \le t - 1 \le \lfloor n/2 \rfloor - 1$, we have $n - 2d - 1 \ge 1$, so $|F_\sigma| \ge 2$ for every $\sigma \in \bigcup_{d=0}^{t-1} \{C, Q\}^d$.

**Lemma 2 (Closed-Form $\mathbb{F}_2$-Linear Expansion of $f_\sigma$).**
*For every $d \in \{0, \dots, t\}$ and every $\sigma = (\sigma_1, \dots, \sigma_d) \in \{C, Q\}^d$, define $q(\sigma) := |\{r \in [d] : \sigma_r = Q\}|$ and*
$$A(\sigma) := A_1 \times A_2 \times \dots \times A_d \subseteq \{0, 1\}^{2d}, \qquad A_r := \begin{cases} \{(1, 1)\} & \text{if } \sigma_r = C, \\ \{(0, 0), (0, 1), (1, 0)\} & \text{if } \sigma_r = Q. \end{cases}$$
*Then $|A(\sigma)| = 3^{q(\sigma)}$, and for every $z \in \{0,1\}^{n - 2d}$,*
$$f_\sigma(z) = \bigoplus_{\alpha \in A(\sigma)} f(\alpha, z).$$

**Proof.** By induction on $d$. For $d = 0$, $A(\varepsilon) = \{\varepsilon\}$ and $f_\varepsilon(z) = f(z)$. Assuming the claim holds for $\sigma \in \{C, Q\}^d$, let $w \in \{0,1\}^{n - 2d - 2}$.
- For $\sigma C$:
  $$f_{\sigma C}(w) = f(\Phi_\sigma(1, 1, w)) = f_\sigma(1, 1, w) = \bigoplus_{\alpha \in A(\sigma)} f(\alpha, 1, 1, w) = \bigoplus_{\alpha' \in A(\sigma C)} f(\alpha', w).$$
- For $\sigma Q$: by Lemma 1(iv),
  $$f_{\sigma Q}(w) = f_\sigma(q_\sigma(w), w) = f_\sigma(0, 0, w) \oplus f_\sigma(0, 1, w) \oplus f_\sigma(1, 0, w) = \bigoplus_{\beta \in \{00, 01, 10\}} \bigoplus_{\alpha \in A(\sigma)} f(\alpha, \beta, w) = \bigoplus_{\alpha' \in A(\sigma Q)} f(\alpha', w).$$
Clearly $|A(\sigma)| = \prod_{r=1}^d |A_r| = 3^{q(\sigma)}$. $\blacksquare$

**Lemma 3 (Density Bound).**
*Let $A_t := \bigsqcup_{d=0}^{t-1} \bigsqcup_{\sigma \in \{C, Q\}^d} F_\sigma$. Then the $2^t - 1$ classes $F_\sigma$ are pairwise disjoint and*
$$|A_t| = (1 - 2^{-t}) \cdot 2^n.$$
*Consequently:*
- *If $\Delta \ge 1$, then $t = 1$ yields $|A_1| = 2^{n-1} \ge 2^{n - \Delta}$.*
- *If $0 < \Delta < 1$ and $t := \lceil \log_2(2/\Delta) \rceil \le \lfloor n/2 \rfloor$, then $|A_t| \ge 2^{n - \Delta}$ and $2^t < 4/\Delta$.*

**Proof.** By induction on $t$, $\{0,1\}^n \setminus A_t = \bigsqcup_{\sigma \in \{C, Q\}^t} R_\sigma$, a disjoint union of $2^t$ sets each of size $2^{n - 2t}$, so $|A_t| = 2^n - 2^t \cdot 2^{n - 2t} = (1 - 2^{-t}) 2^n$. The number of classes is $\sum_{d=0}^{t-1} 2^d = 2^t - 1$.

For $\Delta \ge 1$ and $t = 1$, $1 - 2^{-1} = 2^{-1} \ge 2^{-\Delta}$. For $\Delta \in (0, 1)$, the function $g(x) = 2^{-x}$ is convex on $[0, 1]$ ($g''(x) = (\ln 2)^2 2^{-x} > 0$), so for every $x \in [0, 1]$,
$$2^{-x} = g((1-x)\cdot 0 + x \cdot 1) \le (1 - x) g(0) + x g(1) = 1 - \frac{x}{2}.$$
Setting $t := \lceil \log_2(2/\Delta) \rceil$ gives $2^{-t} \le \Delta / 2$, hence $1 - 2^{-t} \ge 1 - \Delta/2 \ge 2^{-\Delta}$, and therefore $|A_t| = (1 - 2^{-t}) 2^n \ge 2^{n - \Delta}$. Finally, $t < \log_2(2/\Delta) + 1 = \log_2(4/\Delta)$ implies $2^t < 4/\Delta$. $\blacksquare$

### Proof of Theorem 1 (Literal `TR01-039` Definition 4.1 + §4.3)

Fix $n \ge 2$, $k \ge 2$, and $f : \{0,1\}^n \to \{0,1\}$. For any $t \in \{1, \dots, \lfloor n/2 \rfloor\}$ and any $\sigma \in \{C, Q\}^d$ ($0 \le d \le t - 1$), construct an abstract decision tree $T_\sigma$ for $F_\sigma$ as follows:
1. The top $n - 2d - 2$ levels form a complete binary decision tree testing $x_{2d+3}, x_{2d+4}, \dots, x_n$ in order. Its $2^{n - 2d - 2}$ nodes at depth $n - 2d - 2$ are in bijection with $w \in \{0,1\}^{n - 2d - 2}$. (If $2d + 2 = n$, this top portion is empty and the root itself corresponds to $w = \varepsilon$.)
2. At each depth-$(n - 2d - 2)$ node $w$, test the variable $x_{i_\sigma(w)}$ where $i_\sigma(w) \in I_{d+1} = \{2d + 1, 2d + 2\}$. Connect both outgoing edges ($x_{i_\sigma(w)} = 0$ and $x_{i_\sigma(w)} = 1$) to leaves, **both labeled $v_\sigma(w)$**.

We verify every condition of `TR01-039` Definition 4.1 + §4.3 for $T_\sigma$:
- **Splitting tree for $F_\sigma$:** Each leaf of $T_\sigma$ is indexed by $(w, \beta) \in \{0,1\}^{n - 2d - 2} \times \{0, 1\}$ and is reached by all inputs $a \in \{0,1\}^n$ satisfying $a_{2d+3..n} = w$ and $a_{i_\sigma(w)} = \beta$. Because $\Phi_\sigma$ preserves coordinates $2d + 1, \dots, n$, the inputs in $F_\sigma$ satisfying $a_{2d+3..n} = w$ are precisely the two elements $\{\Phi_\sigma(u, v, w) : (u, v) \in S^F_\sigma(w)\}$. By Lemma 1(ii), exactly one of these two inputs has $a_{i_\sigma(w)} = 0$ and the other has $a_{i_\sigma(w)} = 1$. Thus every leaf of $T_\sigma$ is reached by **exactly one** input from $F_\sigma$.
- **$0$-balance:** Every branch of $T_\sigma$ has length $(n - 2d - 2) + 1 = n - 2d - 1$, so $d_{\mathrm{ave}}(T_\sigma) = d_{\min}(T_\sigma) = n - 2d - 1 \le \Delta + d_{\min}(T_\sigma)$ for every $\Delta \ge 0$.
- **Respects $f$ on $F_\sigma$:** For every $a = \Phi_\sigma(u, v, w) \in F_\sigma$, $T_\sigma(a) = v_\sigma(w) = f_\sigma(u, v, w) = f(a)$ by Lemma 1(iii).
- **$2$-set redundancy ($I_{d+1} = \{2d + 1, 2d + 2\}$, $|I_{d+1}| = 2 \le k$):** Every branch $p$ of $T_\sigma$ ends at a depth-$(n - 2d - 2)$ test node $w$ labeled by $x_{i_\sigma(w)}$ with $i_\sigma(w) \in I_{d+1}$. Let $a \in \{0,1\}^n$ be *any* input reaching node $w$ from the root of $T_\sigma$. Since only variables in $\{x_{2d+3}, \dots, x_n\}$ are tested above node $w$, while $i_\sigma(w) \in \{2d + 1, 2d + 2\}$, both $a_{i_\sigma(w) \to 0}$ and $a_{i_\sigma(w) \to 1}$ also reach node $w$ from the root of $T_\sigma$ and immediately step into its two child leaves, which both carry label $v_\sigma(w)$. Hence $T_\sigma(a_{i_\sigma(w) \to 0}) = v_\sigma(w) = T_\sigma(a_{i_\sigma(w) \to 1})$.

Now finish Theorem 1:
- **Case $\Delta \ge 1$ ($t = 1$):** Let $P$ be *any* unrestricted b.p. computing $f$ of size $L = \mathrm{BP}(f)$. Take $A := A_1 = F_\varepsilon$ ($|A| = 2^{n-1} \ge 2^{n - \Delta}$) and distribute all inputs of $A$ to the source node of $P$ (which every input reaches). This yields a single class $F_\varepsilon$ of size $2^{n-1} \ge 2$ with the $0$-balanced $2$-set redundant splitting tree $T_\varepsilon$ above. Thus $P$ is already $k$-set redundant $\Delta$-balanced, giving $\mathrm{BBP}_{k, \Delta}(f) = \mathrm{BP}(f)$.
- **Case $0 < \Delta < 1$ with $t := \lceil \log_2(2/\Delta) \rceil \le \lfloor n/2 \rfloor$:** Let $P$ be an optimal unrestricted b.p. for $f$ of size $L = \mathrm{BP}(f)$. Prepend a chain of $2^t - 2$ dummy test nodes $w_1 \to w_2 \to \dots \to w_{2^t - 2} \to w_{2^t - 1} := \mathrm{source}(P)$ (where each dummy node tests $x_1$ with both outgoing edges directed to the next node in the chain; cf. `TR01-039` Proof of Theorem 4.2, p. 10). Every input in $\{0,1\}^n$ passes through all $2^t - 1$ nodes $w_1, \dots, w_{2^t - 1}$. Distribute the $2^t - 1$ pairwise disjoint classes $F_\sigma$ ($\sigma \in \bigcup_{d=0}^{t-1} \{C, Q\}^d$) one-to-one among $w_1, \dots, w_{2^t - 1}$. By Lemma 3, $|A_t| \ge 2^{n - \Delta}$ and the resulting program computes $f$ with size $L + 2^t - 2 < L + 4/\Delta$. $\blacksquare$

---

## 4. Proof of Theorems 2 and 3 (Strict Program-Consistent + Full-Node-Reachability Collapse)

We now prove that the collapse survives intact even under the strictest strengthening $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f)$: every splitting tree $T_\sigma$ is literally a §3.2 extension of the §3.1 canonical decision tree $T_{F_\sigma, v_\sigma}$ within the program $P^*_t$, every class $F_\sigma$ is the *exact* set of all inputs in $\{0,1\}^n$ reaching $v_\sigma$, and $P^*_t$ has strictly two sinks ($\mathsf{sink}_0, \mathsf{sink}_1$) and no unreachable non-sink nodes.

### 4.1 Constant-Function Case ($s = 0$)

If $f \equiv c \in \{0, 1\}$ is constant, construct $P^*$ with strictly two sinks $\mathsf{sink}_0, \mathsf{sink}_1$ and a single non-sink source node $v$ labeled $x_1$ with both outgoing edges directed to $\mathsf{sink}_c$. Then $\mathrm{size}(P^*) = 3$. Distribute $A = \{0,1\}^n$ (exact set reaching $v$, $|A| = 2^n = 2^{n-0}$) to $v$. The §3.1 canonical tree $T_{A, v}$ tests $x_1$ with two leaves labeled $c$; extending each leaf by a complete binary tree on $x_2, \dots, x_n$ (all leaves labeled $c$) yields a $0$-balanced splitting tree for $A$ at $v$ within $P^*$ with $I = \{1\}$ redundant. Hence $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le 3$ for every $k \ge 1$ and $\Delta \ge 0$ (and since $\mathrm{BP}(f) \ge 2$, $3 < 10 \cdot \mathrm{BP}(f)$).

### 4.2 Hardwiring and $\mathbb{F}_2$-XOR Subprograms

For the remainder of Section 4, assume $f : \{0,1\}^n \to \{0,1\}$ ($n \ge 2$) is **non-constant**, and let $P_f$ be an unrestricted b.p. computing $f$ of minimum size $L = \mathrm{BP}(f) \ge 3$. By minimality of $L$ (since merging sinks of equal label never increases size, and a non-constant function requires both a $0$-sink and a $1$-sink), $P_f$ has strictly two sinks ($\mathsf{sink}_0, \mathsf{sink}_1$) and $s := L - 2 \ge 1$ non-sink nodes.

**Lemma 4 (Hardwiring and XOR Subprograms).**
1. *For any partial assignment $\alpha$ to a subset of variables $S \subseteq [n]$, there is a branching program $P_{f, \alpha}$ computing the restricted function $f|_{x_S = \alpha}$ with at most $s$ non-sink nodes such that no node of $P_{f, \alpha}$ tests any variable in $S$. (If $f|_{x_S = \alpha}$ is constant $c \in \{0, 1\}$, then $P_{f, \alpha}$ has $0$ non-sink nodes and reduces to a direct wire to constant $c$.)*
2. *For every $d \in \{0, \dots, t - 1\}$, every $\sigma \in \{C, Q\}^d$, and any fixed assignment $(x_{2d+1}, x_{2d+2}) = (u, v) \in \{0, 1\}^2$, there is a sub-branching program $P(f_\sigma)_{u, v}$ with two exits (representing outputs $0$ and $1$) computing $f_\sigma(u, v, w)$ using at most*
   $$\big(2 \cdot 3^{q(\sigma)} - 1\big) s$$
   *non-sink nodes, such that **no node of $P(f_\sigma)_{u, v}$ tests any variable in $\{x_1, \dots, x_{2d+2}\}$**.*

**Proof.**
1. Since $P_f$ is a finite DAG, for every node $u \in V(P_f)$, following outgoing edges consistent with $x_S = \alpha$ whenever a node tests a variable in $S$ terminates at a unique node $\rho_\alpha(u)$ which is either a sink or tests a variable in $[n] \setminus S$. Setting the new source to $\rho_\alpha(\mathrm{source}(P_f))$, redirecting every outgoing edge $(u, w)$ of each node testing $[n] \setminus S$ to $(u, \rho_\alpha(w))$, and deleting unreachable non-sink nodes yields a valid DAG $P_{f, \alpha}$ with at most $s$ non-sink nodes testing only $[n] \setminus S$ and computing $f|_{x_S = \alpha}$.
2. By Lemma 2, $f_\sigma(u, v, w) = \bigoplus_{\alpha \in A(\sigma)} f(\alpha, u, v, w)$, where $m := |A(\sigma)| = 3^{q(\sigma)}$. Enumerate $A(\sigma) = \{\alpha^{(1)}, \dots, \alpha^{(m)}\}$. By Part 1, each restricted subprogram $P^{(j)} := P_{f, (\alpha^{(j)}, u, v)}$ has at most $s$ non-sink nodes and tests only variables in $\{x_{2d+3}, \dots, x_n\}$. Chain them sequentially while maintaining the running 1-bit parity $p \in \{0, 1\}$:
   - Stage $1$: run one copy of $P^{(1)}$ ($\le s$ non-sink nodes); its $0$-exit and $1$-exit represent parity states $0$ and $1$.
   - Stage $j$ ($2 \le j \le m$): from each parity state $p \in \{0, 1\}$, run a fresh copy of $P^{(j)}$ ($\le 2s$ non-sink nodes total for stage $j$), routing exit $b \in \{0, 1\}$ of the $p$-copy to parity state $p \oplus b$ of stage $j + 1$ (or to exit $p \oplus b$ of $P(f_\sigma)_{u, v}$ when $j = m$). Whenever some $P^{(j)}$ has $0$ non-sink nodes (constant $c$), wire parity state $p$ directly to $p \oplus c$ at cost $0$.

   The total number of non-sink nodes is at most $s + (m - 1) \cdot 2s = (2m - 1)s = (2 \cdot 3^{q(\sigma)} - 1)s$, and every node tests only variables in $\{x_{2d+3}, \dots, x_n\}$. $\blacksquare$

### 4.3 Explicit Construction of the Strict Program $P^*_t$

Fix $t \in \{1, \dots, \lfloor n/2 \rfloor\}$. We construct a branching program $P^*_t$ with strictly two sinks $\mathsf{sink}_0, \mathsf{sink}_1$ by assembling three disjointly instantiated components:

1. **Fallback copy of $P_f$:** One copy of $P_f$ ($s$ non-sink nodes), with entry node $r_f$ and exits wired to $\mathsf{sink}_0, \mathsf{sink}_1$, to evaluate inputs outside $A_t$.
2. **Class-evaluation subprograms $P_{\mathrm{maj}, \sigma}$ (for every $d \in \{0, \dots, t - 1\}$ and $\sigma \in \{C, Q\}^d$):**
   We build a subprogram $P_{\mathrm{maj}, \sigma}$ rooted at a dedicated non-sink node $v_\sigma$ computing $v_\sigma(w) = \mathrm{MAJ}(b_{00}(w), b_{01}(w), b_{10}(w))$:
   - Instantiate one copy of $P(f_\sigma)_{0, 0}$, two copies of $P(f_\sigma)_{0, 1}$ (for $b_{00} = 0$ and $b_{00} = 1$), and one shared copy of $P(f_\sigma)_{1, 0}$ (entered whenever $b_{00} \ne b_{01}$):
     - From $b_{00} = 0$, run copy 1 of $P(f_\sigma)_{0, 1}$: $0$-exit $\to \mathsf{sink}_0$, $1$-exit $\to P(f_\sigma)_{1, 0}$.
     - From $b_{00} = 1$, run copy 2 of $P(f_\sigma)_{0, 1}$: $0$-exit $\to P(f_\sigma)_{1, 0}$, $1$-exit $\to \mathsf{sink}_1$.
     - Exits of $P(f_\sigma)_{1, 0}$ go to $\mathsf{sink}_0$ and $\mathsf{sink}_1$.
   - Delete any non-sink nodes inside this subprogram unreachable from its entry.
   - **Dedicated non-sink entry $v_\sigma$:** If the resulting subprogram has at least one non-sink node, designate its entry node as $v_\sigma$. Otherwise $v_\sigma(w) \equiv c \in \{0, 1\}$ is constant (0 non-sink nodes); insert **one** fresh dummy decision node $v_\sigma$ whose both outgoing edges go directly to $\mathsf{sink}_c$, labeled by:
     - $x_{2d+3}$ if $2d + 2 < n$, or
     - $x_{i_\sigma(\varepsilon)} \in I_{d+1}$ if $2d + 2 = n$ (possible only when $n = 2t$ is even and $d = t - 1$).
   - By Lemma 4(2) and $s \ge 1$, the number of non-sink nodes in $P_{\mathrm{maj}, \sigma}$ is at most
     $$\max\!\big(4(2 \cdot 3^{q(\sigma)} - 1) s,\; 1\big) = 4(2 \cdot 3^{q(\sigma)} - 1) s.$$
   - Crucially, whenever $2d + 2 < n$, **no node of $P_{\mathrm{maj}, \sigma}$ tests any variable in $\{x_1, \dots, x_{2d+2}\}$**.

3. **Top-down router tree $\{\mathsf{Router}_\sigma\}$ (for every $d \in \{0, \dots, t - 1\}$ and $\sigma \in \{C, Q\}^d$):**
   Define targets $\mathrm{next}_C(\sigma) := \mathrm{entry}(\mathsf{Router}_{\sigma C})$ and $\mathrm{next}_Q(\sigma) := \mathrm{entry}(\mathsf{Router}_{\sigma Q})$ if $d < t - 1$, and $\mathrm{next}_C(\sigma) := \mathrm{next}_Q(\sigma) := r_f$ if $d = t - 1$.
   Construct $\mathsf{Router}_\sigma$ as follows:
   - First compute $(b_{00}(w), b_{01}(w))$ using one copy of $P(f_\sigma)_{0, 0}$ and two copies of $P(f_\sigma)_{0, 1}$:
     - On $b_{00} = b_{01}$ (Case 1), route to gadget entry $\mathsf{case}_1$.
     - On $(b_{00}, b_{01}) = (0, 1)$, run copy 1 of $P(f_\sigma)_{1, 0}$: $0$-exit $\to \mathsf{case}_{2a}$, $1$-exit $\to \mathsf{case}_{2b}$.
     - On $(b_{00}, b_{01}) = (1, 0)$, run copy 2 of $P(f_\sigma)_{1, 0}$: $0$-exit $\to \mathsf{case}_{2b}$, $1$-exit $\to \mathsf{case}_{2a}$.
   - **Decision gadget on $(u, v) = (x_{2d+1}, x_{2d+2})$:**
     - If $d < t - 1$ (general 3-way split, **7 nodes**):
       - $\mathsf{case}_1$: $g_1$ tests $u$ ($0 \to v_\sigma$, $1 \to g_2$); $g_2$ tests $v$ ($0 \to \mathrm{next}_Q(\sigma)$, $1 \to \mathrm{next}_C(\sigma)$).
       - $\mathsf{case}_{2a}$: $g_3$ tests $v$ ($0 \to v_\sigma$, $1 \to g_4$); $g_4$ tests $u$ ($0 \to \mathrm{next}_Q(\sigma)$, $1 \to \mathrm{next}_C(\sigma)$).
       - $\mathsf{case}_{2b}$: $g_5$ tests $u$ ($0 \to g_6$, $1 \to g_7$); $g_6$ tests $v$ ($0 \to \mathrm{next}_Q(\sigma)$, $1 \to v_\sigma$); $g_7$ tests $v$ ($0 \to v_\sigma$, $1 \to \mathrm{next}_C(\sigma)$).
     - If $d = t - 1$ (here $\mathrm{next}_C(\sigma) = \mathrm{next}_Q(\sigma) = r_f$, so we merge to a **4-node** gadget):
       - $\mathsf{case}_1$: $u_1$ tests $u$ ($0 \to v_\sigma$, $1 \to r_f$).
       - $\mathsf{case}_{2a}$: $u_2$ tests $v$ ($0 \to v_\sigma$, $1 \to r_f$).
       - $\mathsf{case}_{2b}$: $u_3$ tests $u$ ($0 \to u_4$, $1 \to u_2$); $u_4$ tests $v$ ($0 \to r_f$, $1 \to v_\sigma$).
   - By Lemma 4(2), $\mathsf{Router}_\sigma$ uses at most $5(2 \cdot 3^{q(\sigma)} - 1) s + 7$ non-sink nodes (and at most $5(2 \cdot 3^{q(\sigma)} - 1) s + 4$ when $d = t - 1$).

Set the source of $P^*_t$ to $\mathrm{entry}(\mathsf{Router}_\varepsilon)$, and prune all non-sink nodes unreachable from the source.

### 4.4 Correctness, Exact Full-Node Reachability, and Acyclicity

- **Acyclicity and validity:** Every internal edge inside $P_{f, \alpha}$ follows the DAG order of $P_f$; stages within $P(f_\sigma)_{u, v}$, $\mathsf{Router}_\sigma$, and $P_{\mathrm{maj}, \sigma}$ are strictly sequential; routers advance strictly from length $d$ to length $d + 1$, or exit into $P_{\mathrm{maj}, \sigma}$ (then sinks) or $r_f$ (then sinks). Thus $P^*_t$ is a valid DAG branching program with strictly two sinks ($\mathsf{sink}_0, \mathsf{sink}_1$) and no unreachable non-sink nodes.
- **Exact reachability invariant:** We claim by induction on $d \in \{0, \dots, t - 1\}$ that the exact set of inputs in $\{0,1\}^n$ reaching $\mathrm{entry}(\mathsf{Router}_\sigma)$ is $R_\sigma$, and the exact set of inputs reaching $v_\sigma$ is $F_\sigma$.
  - For $d = 0$, $\mathrm{entry}(\mathsf{Router}_\varepsilon)$ is the source, reached by $R_\varepsilon = \{0,1\}^n$.
  - Assume $\mathrm{entry}(\mathsf{Router}_\sigma)$ is reached by exactly $R_\sigma$. Since $\mathsf{Router}_\sigma$ is entered only via its entry, any $a \in R_\sigma$ has the form $a = \Phi_\sigma(u, v, w)$ with $u = a_{2d+1}, v = a_{2d+2}, w = a_{2d+3..n}$. The $b_{00}, b_{01}, b_{10}$ subprograms evaluate $f_\sigma(0, 0, w), f_\sigma(0, 1, w), f_\sigma(1, 0, w)$ (by Lemma 2 and Lemma 4(2)), and the decision gadget on $(u, v)$ matches Lemma 1 identically:
    - $a$ is routed to $v_\sigma$ iff $(u, v) \in S^F_\sigma(w)$, i.e., iff $a \in F_\sigma$;
    - $a$ is routed to $\mathrm{next}_C(\sigma)$ iff $(u, v) = (1, 1)$, i.e., iff $a \in R_{\sigma C}$;
    - $a$ is routed to $\mathrm{next}_Q(\sigma)$ iff $(u, v) = q_\sigma(w)$, i.e., iff $a \in R_{\sigma Q}$.
  - Since no edge from any other router, $P_{\mathrm{maj}, \tau}$, or $P_f$ enters $v_\sigma$ or $\mathrm{entry}(\mathsf{Router}_{\sigma C}), \mathrm{entry}(\mathsf{Router}_{\sigma Q})$, the inductive claim holds. In particular, every $v_\sigma$ is reached by $|F_\sigma| = 2^{n - 2d - 1} \ge 2$ inputs (so no $v_\sigma$ is pruned), and $F_\sigma$ is the **exact full set** of inputs reaching $v_\sigma$.
- **Exact computation of $f$:** If $a \in F_\sigma$ ($a = \Phi_\sigma(u, v, w)$), then after reaching $v_\sigma$, $P^*_t$ executes $P_{\mathrm{maj}, \sigma}$ and outputs $v_\sigma(w) = f_\sigma(u, v, w) = f(a)$ by Lemma 1(iii). If $a \notin A_t$, then $a$ exits a depth-$(t-1)$ router into $r_f$ and executes $P_f$, outputting $P_f(a) = f(a)$. Thus $P^*_t$ computes $f$ identically on $\{0,1\}^n$.

### 4.5 Exact §3.1 Canonical Tree Structure and §3.2 Splitting-Tree Extension

**Lemma 5 (Subcube Structure of $T_{F_\sigma, v_\sigma}$).**
*For every $\sigma \in \{C, Q\}^d$ ($0 \le d \le t - 1$), let $T_{F_\sigma, v_\sigma}$ be the §3.1 canonical decision tree for $F_\sigma$ at node $v_\sigma$ within $P^*_t$.*
1. *If $2d + 2 = n$ (degenerate bottom level for even $n = 2t$), then $T_{F_\sigma, v_\sigma}$ itself consists of a single test on $x_{i_\sigma(\varepsilon)} \in I_{d+1}$ with two leaves labeled $v_\sigma(\varepsilon)$.*
2. *If $2d + 2 < n$, then every root-to-leaf branch $p$ of $T_{F_\sigma, v_\sigma}$ tests a set $S_p \subseteq \{2d + 3, \dots, n\}$ of distinct variables (testing no variable in $\{1, \dots, 2d + 2\}$), and the set of inputs from $F_\sigma$ reaching leaf $p$ is precisely*
   $$F_{\sigma, p} = \big\{\Phi_\sigma(u, v, w) : w \in W_p,\; (u, v) \in S^F_\sigma(w)\big\},$$
   *where $W_p := \{w \in \{0,1\}^{n - 2d - 2} : w|_{S_p} = \gamma_p\}$ is the full subcube of $\{0,1\}^{n - 2d - 2}$ determined by the outcomes $\gamma_p \in \{0,1\}^{S_p}$ along $p$; moreover, the leaf label $\lambda_p$ equals $v_\sigma(w) = f(a)$ for all $a \in F_{\sigma, p}$.*

**Proof.**
1. When $2d + 2 = n$, $P_{\mathrm{maj}, \sigma}$ is the single dummy node $v_\sigma$ testing $x_{i_\sigma(\varepsilon)}$ with both outgoing edges directed to $\mathsf{sink}_{v_\sigma(\varepsilon)}$. The two inputs in $F_\sigma$ take opposite values on $x_{i_\sigma(\varepsilon)}$ by Lemma 1(ii), so neither edge is deleted or contracted in §3.1.
2. When $2d + 2 < n$, every non-sink node of $P_{\mathrm{maj}, \sigma}$ tests a variable in $\{2d + 3, \dots, n\}$. Consider the raw unfolded tree $\widehat{T}$ of $P_{\mathrm{maj}, \sigma}$ rooted at $v_\sigma$ (before §3.1 deletion and contraction). For any node $\widehat{w}$ of $\widehat{T}$, the root-to-$\widehat{w}$ path specifies a sequence of tests $(x_{j_1} = \beta_1), \dots, (x_{j_\ell} = \beta_\ell)$ with all $j_r \in \{2d + 3, \dots, n\}$.
   - If the test sequence is inconsistent (assigning both $0$ and $1$ to some variable), then zero inputs in $\{0,1\}^n$ reach $\widehat{w}$, so $\widehat{w}$ is deleted.
   - If the test sequence is consistent, let $S(\widehat{w}) := \{j_1, \dots, j_\ell\} \subseteq \{2d + 3, \dots, n\}$ and let $\gamma(\widehat{w}) \in \{0,1\}^{S(\widehat{w})}$ be the unique assignment it prescribes. Because $F_\sigma$ contains two inputs for *every* $w \in \{0,1\}^{n - 2d - 2}$ (whose last $n - 2d - 2$ coordinates equal $w$), the subset of $F_\sigma$ reaching $\widehat{w}$ is precisely $\{\Phi_\sigma(u, v, w) : w \in W(\widehat{w}),\, (u, v) \in S^F_\sigma(w)\}$, where $W(\widehat{w}) := \{w : w|_{S(\widehat{w})} = \gamma(\widehat{w})\}$ has size $2^{n - 2d - 2 - |S(\widehat{w})|} \ge 1$. Thus $\widehat{w}$ is reached by at least $2$ inputs from $F_\sigma$ and is *not* deleted.
   - If $\widehat{w}$ is a non-sink node testing $x_j$ ($j \in \{2d + 3, \dots, n\}$): if $j \in S(\widehat{w})$, then one child is consistent and the other is inconsistent (deleted), so $\widehat{w}$ has out-degree $1$ after deletion and is contracted in §3.1; if $j \notin S(\widehat{w})$, then both children are consistent (hence kept), so $\widehat{w}$ remains in $T_{F_\sigma, v_\sigma}$ as a branching node testing the fresh variable $x_j$.

   Consequently, after deletion and contraction, every branch $p$ of $T_{F_\sigma, v_\sigma}$ tests only distinct variables $S_p \subseteq \{2d + 3, \dots, n\}$, receives exactly $F_{\sigma, p}$ over the full subcube $W_p$, and carries the label $\lambda_p = P^*_t(a) = f(a) = v_\sigma(w)$ of the sink reached by all $a \in F_{\sigma, p}$. $\blacksquare$

**Section 3.2 Extension to $T_\sigma$:**
- If $2d + 2 = n$, set $T_\sigma := T_{F_\sigma, v_\sigma}$ (depth $1 = n - 2d - 1$, $2$ leaves labeled $v_\sigma(\varepsilon)$, $x_{i_\sigma(\varepsilon)} \in I_{d+1}$ redundant).
- If $2d + 2 < n$, extend each leaf $p$ of $T_{F_\sigma, v_\sigma}$ (following §3.2 p. 5 verbatim) as follows:
  1. Attach a complete binary decision tree testing all $(n - 2d - 2) - |S_p|$ remaining variables in $\{2d + 3, \dots, n\} \setminus S_p$ in increasing order. None of these variables were tested along $p$. Each leaf of this intermediate tree corresponds to a unique $w \in W_p$ at total depth $|S_p| + (n - 2d - 2 - |S_p|) = n - 2d - 2$ from the root of $T_\sigma$, and is reached by precisely the two inputs $\{\Phi_\sigma(u, v, w) : (u, v) \in S^F_\sigma(w)\}$.
  2. At each intermediate node $w \in W_p$, attach a single test on variable $x_{i_\sigma(w)}$ where $i_\sigma(w) \in I_{d+1} = \{2d + 1, 2d + 2\}$ (not tested above $w$), and label both new leaves by $\lambda_p = v_\sigma(w)$.

Every leaf of $T_\sigma$ is reached by **exactly one** input from $F_\sigma$ (by Lemma 1(ii)); every branch of $T_\sigma$ has length **exactly $n - 2d - 1$** (so $d_{\mathrm{ave}}(T_\sigma) = d_{\min}(T_\sigma)$, i.e., $T_\sigma$ is **$0$-balanced**); $T_\sigma$ extends $T_{F_\sigma, v_\sigma}$ within $P^*_t$ and respects $f$ on $F_\sigma$; and for $I_{d+1} = \{2d + 1, 2d + 2\}$ ($|I_{d+1}| = 2 \le k$), every branch ends at a test node $w$ on $x_{i_\sigma(w)}$ ($i_\sigma(w) \in I_{d+1}$) where *every* input $a \in \{0,1\}^n$ reaching node $w$ from the root of $T_\sigma$ satisfies $T_\sigma(a_{i_\sigma(w) \to 0}) = \lambda_p = T_\sigma(a_{i_\sigma(w) \to 1})$ (since $x_{i_\sigma(w)}$ is not tested above $w$ and both children of $w$ are leaves labeled $\lambda_p$).

### 4.6 Exact Size Bounds (Completing Theorems 2 and 3)

Recall $s = L - 2 \ge 1$ for non-constant $f$. For each $\sigma \in \{C, Q\}^d$ ($0 \le d \le t - 1$):
- $\mathsf{Router}_\sigma$ contributes at most $5(2 \cdot 3^{q(\sigma)} - 1) s + 7$ non-sink nodes (or $+ 4$ at $d = t - 1$),
- $P_{\mathrm{maj}, \sigma}$ contributes at most $4(2 \cdot 3^{q(\sigma)} - 1) s$ non-sink nodes.

Adding the $s$ non-sink nodes of the fallback copy of $P_f$ and the $2$ sinks $\mathsf{sink}_0, \mathsf{sink}_1$:

- **Proof of Theorem 2 ($t = 1$, $\Delta \ge 1$):** Here $d = 0$, $\sigma = \varepsilon$, $q(\varepsilon) = 0$, $2 \cdot 3^0 - 1 = 1$, and the bottom-level gadget has $4$ nodes. Hence
  $$\mathrm{size}(P^*_1) \le (5s + 4) + 4s + s + 2 = 10s + 6 = 10(L - 2) + 6 = 10L - 14 < 10L.$$
  By Lemma 3, $|A_1| = 2^{n-1} \ge 2^{n - \Delta}$. This proves Theorem 2. $\blacksquare$

- **Proof of Theorem 3 (general $t \in \{1, \dots, \lfloor n/2 \rfloor\}$, $\Delta \in [2^{1 - \lfloor n/2 \rfloor}, 1]$):**
  Using $\sum_{d=0}^{t-1} \sum_{\sigma \in \{C, Q\}^d} 3^{q(\sigma)} = \sum_{d=0}^{t-1} (1 + 3)^d = \frac{4^t - 1}{3}$ and $\sum_{d=0}^{t-1} 2^d = 2^t - 1$,
  $$\begin{aligned}
  \mathrm{size}(P^*_t) &\le \sum_{d=0}^{t-1} \sum_{\sigma \in \{C, Q\}^d} \Big(9(2 \cdot 3^{q(\sigma)} - 1) s + 7\Big) + s + 2 \\
  &= 9\left(\frac{2(4^t - 1)}{3} - (2^t - 1)\right) s + 7(2^t - 1) + s + 2 \\
  &= \big(6 \cdot 4^t - 9 \cdot 2^t + 4\big) s + 7 \cdot 2^t - 5.
  \end{aligned}$$
  Substituting $s = L - 2$:
  $$\mathrm{size}(P^*_t) \le \big(6 \cdot 4^t - 9 \cdot 2^t + 4\big) L - \big(12 \cdot 4^t - 25 \cdot 2^t + 13\big).$$
  For every integer $t \ge 1$, $12 \cdot 4^t - 25 \cdot 2^t + 13 = (2^t - 1)(12 \cdot 2^t - 13) \ge 1 \cdot 11 = 11$, so
  $$\mathrm{size}(P^*_t) \le \big(6 \cdot 4^t - 9 \cdot 2^t + 4\big) L - 11 < 6 \cdot 4^t \cdot L.$$
  Choosing $t := \lceil \log_2(2/\Delta) \rceil$ (valid since $\Delta \ge 2^{1 - \lfloor n/2 \rfloor} \implies t \le \lfloor n/2 \rfloor$), Lemma 3 gives $|A_t| \ge 2^{n - \Delta}$ and $2^t < 4/\Delta$, hence $4^t < 16/\Delta^2$ and
  $$\mathrm{size}(P^*_t) < 6 \cdot \frac{16}{\Delta^2} \cdot L = \frac{96}{\Delta^2} \cdot \mathrm{BP}(f). \qquad \blacksquare$$

---

## 5. Implications and the Remaining $\Delta = 0$ Boundary

1. **Resolution of `TR01-039` §4.3 (p. 15):**
   Jukna and Žák proved exponential lower bounds ($2^{\Omega(\sqrt{n})}$ for $\mathrm{Clique}_{n, \sqrt{n}}$ and $\exp(\Omega((n/\log n)^{1/2}))$ for $\pi_n(X)$) for $1$-redundant $\Delta$-balanced branching programs up to $\Delta = n^{\Omega(1)}$, while showing linear codes and Ajtai's function admit $O(n^2)$-size $1$-redundant programs at $\Delta = 1, 2$. When relaxing the redundancy condition to $|I| \le k$ (even for $k = 2$), they noted that $\pi_n(X)$ drops to size $O(n^2)$ and asked for lower bounds in the relaxed model.

   Theorems 1–3 show that this phenomenon is **universal**, not specific to $\pi_n(X)$: for *every* $k \ge 2$ and *every* $\Delta > 0$ (even $\Delta = 1/\mathrm{poly}(n)$), *every* Boolean function $f$ in $\mathrm{L/poly}$ has a polynomial-size $k$-set redundant $\Delta$-balanced branching program (even in the strict §3.2 program-consistent + full-node-reachability model, and with strictly $0$-balanced splitting trees). For $\Delta \ge 1$ (including the exact $\Delta = 1$ regime where $\pi_n(X)$ becomes $O(n^2)$), $\mathrm{BBP}_{k, \Delta}(f) = \mathrm{BP}(f)$ literally and $\mathrm{BBP}^{\mathrm{strict}}_{k, \Delta}(f) \le 10 \cdot \mathrm{BP}(f)$. Consequently:
   - $\mathrm{Clique}_{n, \sqrt{n}}$ has $\mathrm{BBP}^{\mathrm{strict}}_{2, 1}(\mathrm{Clique}_{n, \sqrt{n}}) \le 10 \cdot \mathrm{BP}(\mathrm{Clique}_{n, \sqrt{n}})$, so any super-polynomial lower bound on $\mathrm{Clique}_{n, \sqrt{n}}$ in the $k = 2, \Delta \ge 1$ model would prove $\mathrm{NP} \not\subseteq \mathrm{L/poly}$.
   - Any $\omega(n^2/\log^2 n)$ lower bound on *any* explicit function in the $k = 2, \Delta = \Omega(1)$ model would break Nechiporuk's 1966 barrier for unrestricted branching programs.
   - Jukna–Žák's Theorem 4.7 short-branch mechanism ($d_{\min}(T) \le n - k_{\mathrm{stab}}$) fails unconditionally at $k = 2$ for *every* Boolean function.

2. **Note on the Exact Zero-Deviation Boundary ($\Delta = 0, k = 2$):**
   The sole parameter setting outside Theorems 1–3 is the exact boundary $\Delta = 0$, where $|A| = 2^n$ (every input in $\{0,1\}^n$ must be distributed) and every splitting tree $T_j$ must be strictly $0$-balanced ($|F_j| = 2^{d_j}$). Two elementary constraints emerge strictly at $\Delta = 0$:
   - *Even $1$-weight:* For any $0$-balanced splitting tree $T_j$ of depth $d_j \ge 1$ respecting $f$ on $F_j$ with redundant set $I_j$, call an internal node $u$ of $T_j$ *redundant* if it tests $x_i$ ($i \in I_j$) and $T_j(a_{i\to 0}) = T_j(a_{i\to 1})$ for all $a \in \{0,1\}^n$ reaching $u$. Every branch passes through at least one redundant node, so the inclusion-maximal (closest to the root) redundant nodes $u_1, \dots, u_m$ have pairwise disjoint subtrees partitioning the leaves of $T_j$. For each $u_\ell$ at depth $r_\ell < d_j$, its two child subtrees are complete binary trees of equal depth $d_j - r_\ell - 1$ computing identical functions on inputs reaching $u_\ell$ (since $T_j$ is read-once, $a$ reaches $u_\ell$ iff $a_{i\to 0}$ and $a_{i\to 1}$ reach $u_\ell$), hence containing equal numbers of $1$-leaves. Summing over $\ell$ gives $|F_j \cap f^{-1}(1)| \equiv 0 \pmod 2$.
   - *Simultaneous $m$-witness bound:* If an input $c \in F_j$ satisfies $f(b) \ne f(c)$ for every $b$ at Hamming distance $\mathrm{dist}(b, c) \le m$ with $b_i \ne c_i$ for some $i \in I_j$, then $d_{\min}(T_j) \le n - m$. Indeed, along the branch $p(c)$ of $T_j$, let $x_i$ ($i \in I_j$) be a redundant test and set $c' := c_{i \to 1 - c_i}$. Since $c \in F_j$, $T_j(c') = T_j(c) = f(c)$. The unique input $b \in F_j$ reaching the leaf of $p(c')$ satisfies $f(b) = T_j(b) = T_j(c') = f(c)$, $b_i = 1 - c_i \ne c_i$ (as $p(c)$ and $p(c')$ diverge at $x_i$), and $\mathrm{dist}(b, c') \le n - d_{\min}(T_j)$ (as $T_j$ is read-once), giving $\mathrm{dist}(b, c) \le n - d_{\min}(T_j) + 1$. Avoiding contradiction forces $n - d_{\min}(T_j) + 1 \ge m + 1$, i.e., $d_{\min}(T_j) \le n - m$.
   - Our recursive $C/Q/F$ decomposition at maximum depth $t = \lfloor n/2 \rfloor$ covers $(1 - 2^{-\lfloor n/2 \rfloor}) 2^n$ inputs and leaves $2^{\lceil n/2 \rceil}$ inputs unallocated. Whether the exact zero-deviation boundary $\Delta = 0, k = 2$ admits super-polynomial lower bounds or also collapses to $\mathrm{BP}(f)$ remains open strictly at $\Delta = 0$.

---

## 6. Mechanized Exact Verification (`verify.py`)

The standalone pure-stdlib script [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/jz-tr01-039-relaxed-balanced-bp/verify.py) (using exclusively exact `int` and `Fraction` arithmetic, with zero floating-point operations, zero `/` or `**` or `pow()`, and zero randomness) independently checks every lemma, construction, and theorem:

```bash
.venv/bin/python -B -W error -u targets/jz-tr01-039-relaxed-balanced-bp/verify.py
```

Verified suites:
1. **Lemma 1:** Exhaustive verification of the partition, splitting coordinate, Majority identity, and XOR identity on all $16$ two-bit functions.
2. **Theorem 1:** Exhaustive construction and independent verification of all `TR01-039` splitting-tree, $0$-balance, respect, and $2$-set redundancy axioms on all $16$ functions ($n = 2$), all $256$ functions ($n = 3$), and all $65{,}536$ functions ($n = 4$).
3. **Theorems 2 & 3 (Strict $P^*_t$):** Literal DAG construction of $P^*_t$ and independent verification of DAG acyclicity, exact evaluation on all $2^n$ inputs, exact size bounds, exact full-node reachability $F_\sigma$, exact closed-form XOR formula (Lemma 2), §3.1 canonical tree unfolding/deletion/contraction, §3.2 splitting-tree extension, exact $0$-balance (`Fraction`), and §4.3 $2$-set redundancy across all $2^n$ inputs on:
   - all $16$ functions on $n = 2$ ($t = 1, \Delta = 1$) and all $256$ functions on $n = 3$ ($t = 1, \Delta = 1$; max observed $\mathrm{size}(P^*_1)/\mathrm{size}(P_f) = 16/3 \le 10$);
   - constant functions on $n = 4$;
   - $\mathrm{Clique}_{4,3}$ ($N = 6$; $t = 1, 2, 3$, $\Delta = 1, 1/2, 1/5$), $\mathrm{Clique}_{5,3}$ ($N = 10$; $t = 1, 2$, $\Delta = 1, 1/2$), Pointer function $\pi_8$ ($n = 8$; $t = 1, 2$), Ajtai's function (`TR01-039` Example 4.5, $n = 6, 8$; $t = 1, 2$), $\mathrm{MAJ}_6$ ($t = 1, 2, 3$), and $\mathrm{PARITY}_6$ ($t = 1, 2, 3$).
4. **Sharpness contrast ($k = 1$ vs. $k = 2$):** Exhaustive verification of Jukna–Žák's Corollary 4.8 strong stability witnesses for $\mathrm{Clique}_{4,3}$ ($k_{\mathrm{stab}} = 1$) and $\mathrm{Clique}_{9,4}$ ($k_{\mathrm{stab}} = 2$).
5. **Exact integer density & size-factor inequalities** for representative rational $\Delta \in (0, 1]$ down to $\Delta = 1/1000$.

---

## References

1. Stasys Jukna and Stanislav Žák, *"On Uncertainty versus Size in Branching Programs"*, Electronic Colloquium on Computational Complexity (ECCC), Report TR01-039 (18 May 2001; rev. 4 March 2002); journal version: *Theoretical Computer Science*, vol. 290, no. 3, pp. 1851–1867 (2003), DOI `10.1016/S0304-3975(02)00323-7`.
2. Stasys Jukna and Stanislav Žák, *"On Branching Programs With Bounded Uncertainty"*, ECCC Report TR98-030 (June 1998); extended abstract in *Proc. ICALP 1998*, Lecture Notes in Computer Science, vol. 1443, pp. 259–270 (1998).
3. É. I. Nechiporuk, *"On a Boolean function"*, *Soviet Mathematics Doklady*, vol. 7, no. 4, pp. 999–1000 (1966).
4. Stanislav Žák, *"Upper bounds for gentle branching programs"*, Technical Report V-788, Institute of Computer Science, Academy of Sciences of the Czech Republic, Prague (1999) (cited as [13] in `TR01-039`).

