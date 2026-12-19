# Full Independence and Exchangeability for Logspace Samplers Are $\mathsf{C_=L}$-Complete

## 1. Problem Statement and Formal Model

### 1.1 Verbatim Open Problem (Watson 2013/2015)

In *The Complexity of Deciding Statistical Properties of Samplable Distributions* (Thomas Watson, ECCC TR13-124, Sept. 2013; *STACS 2014*, pp. 663–674; *Theory of Computing* **11**(1):1–34, March 2015, `DOI:10.4086/toc.2015.v011a001`), Watson proves that deciding statistical properties (including uniformity, i.i.d., full independence, identically distributed marginals, exchangeability, and all $15$ languages in Fact 2.3) is $\mathsf{C_=P}$-complete for general and depth-3 circuit samplers, gives linear-time algorithms for 2-local $(1, n)$-samplers, and poses the complexity of the exact problems for logspace samplers:

> **Section 2.2 (p. 6):** *"One can also consider logspace samplers that have streaming/one-way access to their random input bits, and which are usually modeled as layered read-once branching programs representing a certain type of (time-inhomogeneous) Markov chain. For logspace samplers, some statistical properties, such as being pairwise independent or having identically distributed marginals, can be decided in polynomial time by straightforward dynamic programming algorithms; the complexities of deciding full independence and exchangeability remain open."*
>
> **Section 7 (Open problems, p. 27):** *"What are the complexities of deciding full independence and exchangeability for logspace samplers?"*

We completely settle both problems (for all $k, n \ge 1$, including arbitrary unbounded coordinate bit-length $k$): **both deciding full independence and deciding exchangeability for logspace samplers are $\mathsf{C_=L}$-complete** under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$). In particular, both lie in
$$\mathsf{C_=L} \subseteq \mathsf{DET} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P},$$
giving the exact logspace analogue of Watson's $\mathsf{C_=P}$-completeness for circuit samplers, together with deterministic polynomial-time search algorithms that output the lexicographically smallest refutation witness on every NO instance.

---

### 1.2 Formal Model of Logspace $(k, n)$-Samplers

Watson (`v011a001.pdf` p. 3) cites Kamp–Rao–Vadhan–Zuckerman `[KRVZ11]` (*JCSS* 77(1):191–220, 2011), Trevisan–Vadhan–Zuckerman `[TVZ05]` (*CC* 14(3):186–227, 2005), and his companion paper `[Wat16]` (*The Complexity of Estimating Min-Entropy*, ECCC TR12-070 / *Comput. Complexity* **25**(1):153–175, 2016) for the standard model of streaming/one-way logspace samplers. In `[Wat16, §1.1 pp. 2–3 & Footnote 3]`, Watson defines a logarithmic-space sampler as a layered directed graph from layer $0$ (unique start vertex) to layer $N$, where each non-final vertex carries a probability distribution on its outgoing edges to the next layer and either each non-start vertex (Moore style, `[Wat16]`) or each edge (Mealy style, `[KRVZ11]`) is labeled with an output bit.

**Definition 1.1 (Logspace $(k, n)$-Sampler).** Given integers $k, n \ge 1$ as part of the input, set $N := kn$. A *(bit-layered Mealy) logspace $(k, n)$-sampler* is a layered directed multigraph $S = (V_0, V_1, \dots, V_N, E)$ such that:
1. $V_0 = \{v_{\mathrm{start}}\}$ has size $1$; the *width* of $S$ is $w := \max_{0 \le t \le N} |V_t|$.
2. $E = \bigsqcup_{t=1}^N E_t$, where each edge $e \in E_t$ goes from $\mathrm{src}(e) \in V_{t-1}$ to $\mathrm{dst}(e) \in V_t$, carries an output bit $b(e) \in \{0, 1\}$, and carries a nonnegative rational probability $p(e) = a_e / b_e \in \mathbb{Q}_{\ge 0}$ encoded in binary ($a_e \in \mathbb{Z}_{\ge 0}$, $b_e \in \mathbb{Z}_{> 0}$).
3. Every non-final vertex $u \in V_{t-1}$ ($1 \le t \le N$) has at least one outgoing edge in $E_t$ and satisfies $\sum_{e \in E_t : \mathrm{src}(e) = u} p(e) = 1$.

A random walk starts at $v_{\mathrm{start}} \in V_0$, at each step $t = 1, \dots, N$ independently samples an outgoing edge $e_t \in E_t$ from the current vertex according to $p(\cdot)$, and outputs the string $y = (b(e_1), \dots, b(e_N)) \in \{0, 1\}^{kn}$, parsed as $n$ consecutive $k$-bit coordinates $y = (y_1, \dots, y_n) \in (\{0, 1\}^k)^n$ with $y_i = (y_{(i-1)k+1}, \dots, y_{ik}) \in \{0, 1\}^k$. We denote the resulting joint distribution by $S(U) = (D_1, \dots, D_n)$ and the total input bit-length of $S$ by $L$.

- $S \in \mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT}$ iff $\Pr[S(U) = y] = \prod_{i=1}^n \Pr[S(U)_i = y_i]$ for all $y = (y_1, \dots, y_n) \in (\{0, 1\}^k)^n$.
- $S \in \mathsf{LOGSPACE\text{-}EXCHANGEABLE}$ iff $\Pr[S(U) = y] = \Pr[S(U) = \pi(y)]$ for all $\pi \in S_n$ and all $y \in (\{0, 1\}^k)^n$, where $\pi(y)_r := y_{\pi(r)}$.

**Lemma 1.2 (Logspace Equivalence of Standard Sampler Variants).** All standard one-way logspace sampler representations reduce in $\mathsf{FL}$ (or directly fit our $\mathsf{C_=L}$ machines) to Definition 1.1:
1. *Moore form (`[Wat16]`):* Vertex bit-labels $b(v) \in \{0, 1\}$ ($v \in V_t$, $t \ge 1$) are the exact special case $b(e) := b(\mathrm{dst}(e))$ of Definition 1.1 with identical width $w$.
2. *Block-labeled form:* If $S$ has $n$ layers and each edge $e = (u, v)$ from layer $i - 1$ to layer $i$ emits a full $k$-bit string $x_e = b_1 \cdots b_k \in \{0, 1\}^k$ with probability $p(e)$, subdividing $e$ into the length-$k$ path $u \xrightarrow{b_1,\, p(e)} (e, 1) \xrightarrow{b_2,\, 1} \cdots \xrightarrow{b_k,\, 1} v$ yields in $\mathsf{FL}$ an equivalent bit-layered Mealy sampler of length $kn$ and width $\le \max(w, |E|)$.
3. *Silent layers (layered ROBPs / clocked one-way logspace TMs reading multiple random coins between output bits):* Allowing silent layers $E_t^{\varepsilon}$ whose edges carry no output bit (with total depth $\mathrm{poly}(|S|)$ and $kn$ emitting layers) is handled directly inside our $\mathsf{C_=L}$ upper bounds (Remark 3.4). If a variable-depth acyclic silent sub-DAG $H_{\mathrm{sub}}$ occurs between consecutive output bits, padding already-arrived emitting vertices with probability-$1$ copy edges $(v, t) \to (v, t + 1)$ to $|V(H_{\mathrm{sub}})|$ layers (upper-bounding the longest path length without needing to compute exact DAG depth) converts it in $\mathsf{FL}$ to fixed silent layers.

---

## 2. Main Theorems

**Theorem 1 ($\mathsf{C_=L}$-Completeness of Full Independence).**
$\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT}$ (for $(k, n)$-samplers with $k, n \ge 1$ part of the input) is **$\mathsf{C_=L}$-complete** under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$). In particular,
$$\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT} \in \mathsf{C_=L} \subseteq \mathsf{DET} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}.$$
Moreover, $\mathsf{C_=L}$-hardness already holds for every fixed $k \ge 1$ on strict Moore/Mealy samplers without silent layers, both with out-degree $\le 2$ and edge probabilities in $\{1/2, 1\}$ (Proposition 4.2, and even with identically distributed marginals for $k \ge 2$ via Proposition 4.3), and when promised that all $n$ coordinate marginals are identically uniform over $\{0, 1\}^k$ using edge probabilities in $\{1/4, 1/2, 1\}$ (Proposition 4.3 and Theorem 4(2)).

**Theorem 2 ($\mathsf{C_=L}$-Completeness of Exchangeability).**
$\mathsf{LOGSPACE\text{-}EXCHANGEABLE}$ (for $(k, n)$-samplers with $k, n \ge 1$ part of the input) is **$\mathsf{C_=L}$-complete** under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$). In particular,
$$\mathsf{LOGSPACE\text{-}EXCHANGEABLE} \in \mathsf{C_=L} \subseteq \mathsf{DET} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}.$$
Moreover, $\mathsf{C_=L}$-hardness already holds for every fixed $k \ge 1$ on strict Moore/Mealy samplers without silent layers, even when promised that all $n$ coordinate marginals are identically distributed (with edge probabilities in $\{1/4, 1/2, 1\}$ for $k = 1$, and out-degree $\le 2$ with probabilities in $\{1/2, 1\}$ for every $k \ge 2$).

**Theorem 3 (Deterministic Polynomial-Time Decision & Lexicographically First Witness Search).**
Let $S$ be a logspace $(k, n)$-sampler of width $w$ and input bit-length $L$.
1. Membership in $\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT}$ is decided sequentially in $O(k n w^3)$ exact integer operations on integers of bit-length $O(n L)$ (zero floating-point arithmetic, zero division/GCD). On every NO instance, the **lexicographically smallest** witness $y^* \in (\{0, 1\}^k)^n$ satisfying $\Pr[S(U) = y^*] \neq \prod_{i=1}^n \Pr[S(U)_i = y^*_i]$ is computed deterministically in $O(k^2 n^2 w^3)$ integer operations on $O(n L)$-bit integers (and lies in $\mathsf{FP}^{\mathsf{C_=L}}$).
2. Membership in $\mathsf{LOGSPACE\text{-}EXCHANGEABLE}$ is decided sequentially in $O(n k w^5)$ exact integer operations on integers of bit-length $O(L)$ (zero floating-point arithmetic, zero division/GCD). On every NO instance, the least index $i \in \{1, \dots, n - 1\}$ and **lexicographically smallest** witness $y^* \in (\{0, 1\}^k)^n$ satisfying $\Pr[S(U) = y^*] \neq \Pr[S(U) = \tau_i(y^*)]$ are computed deterministically in $O(k^2 n^2 w^3 + k^2 n w^5)$ integer operations on $O(L)$-bit integers (and lie in $\mathsf{FP}^{\mathsf{C_=L}}$).

**Theorem 4 (Complete Landscape for Watson's Fact 2.3 on Logspace Samplers).**
1. For arbitrary unbounded $k, n \ge 1$ and every constant $K \ge 2$, all $15$ languages in Watson's Fact 2.3 (`UNIFORM`, `IID`, `FULLY-INDEPENDENT`, `IDENTICALLY-DISTRIBUTED`, `EXCHANGEABLE`, `K-WISE-UNIFORM`, `K-WISE-INDEPENDENT`, `K-WISE-EXCHANGEABLE`, `2-WISE-UNCORRELATED`, `K-EXISTS-UNIFORM`, `K-EXISTS-INDEPENDENT`, `K-EXISTS-IDENTICALLY-DISTRIBUTED`, `K-EXISTS-EXCHANGEABLE`, `2-EXISTS-UNCORRELATED`, `NON-DISCORDANT`) belong to $\mathsf{C_=L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$ for logspace $(k, n)$-samplers.
2. Already in the strict Moore/Mealy model without silent layers, the $9$ universal languages (`UNIFORM`, `IID`, `FULLY-INDEPENDENT`, `IDENTICALLY-DISTRIBUTED`, `EXCHANGEABLE`, `K-WISE-UNIFORM`, `K-WISE-INDEPENDENT`, `K-WISE-EXCHANGEABLE`, `2-WISE-UNCORRELATED`) are $\mathsf{C_=L}$-complete.
3. In the silent-layer model (e.g., streaming one-way logspace Turing machines), Watson's promise problem `PANOPTIC-STATS` itself is $\mathsf{prC_=L}$-hard (via a width-$6$ logspace realization of Watson's Lemma 3.1), so all $15$ languages in Fact 2.3 are $\mathsf{C_=L}$-complete.

---

## 3. Exact Integer Formulation and $\mathsf{C_=L}$ Membership (Upper Bounds)

### 3.1 Cleared-Denominator Matrix Representation and Elementary $\#\mathsf{L}$ Subroutines

Recall (Álvarez–Jenner 1993; Allender–Ogihara 1996, *RAIRO* 30(1):1–21) that $\#\mathsf{L}$ is the class of functions $f : \{0, 1\}^* \to \mathbb{Z}_{\ge 0}$ counting the accepting computation paths of a clocked (polynomially step-bounded) nondeterministic logspace Turing machine, $\mathsf{GapL} = \#\mathsf{L} - \#\mathsf{L}$, and
$$\mathsf{C_=L} = \bigl\{\mathcal{L} \subseteq \{0, 1\}^* : \exists f_1, f_2 \in \#\mathsf{L}\text{ such that }\forall x,\; x \in \mathcal{L} \iff f_1(x) = f_2(x)\bigr\}.$$
*(Self-contained inclusion $\mathsf{C_=L} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$:* The configuration graph of a clocked $\mathsf{NL}$ machine on an input of length $L$ is a polynomial-size layered DAG of depth $D' \le \mathrm{poly}(L)$ and width $W' \le \mathrm{poly}(L)$. Its accepting path count equals the $(s, t)$-entry of the iterated product $\prod_{\ell=1}^{D'} A_\ell$ of $W' \times W'$ adjacency matrices with $O(1)$-bit entries. Evaluating $\prod_{\ell=1}^{D'} A_\ell$ via a balanced binary tree of $\lceil \log_2 D' \rceil$ parallel matrix multiplications over $O(D' \log W')$-bit integers places every $\#\mathsf{L}$ function — and hence equality testing in $\mathsf{C_=L}$ — inside $\mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$.)

Let $S = (V_0, \dots, V_N, E)$ be a logspace $(k, n)$-sampler ($N = kn$) of input bit-length $L$. For each layer $t \in \{1, \dots, N\}$ and edge $e \in E_t$ with probability $p(e) = a_e / b_e$, define the exact nonnegative integers
$$D_t := \prod_{e' \in E_t} b_{e'} \in \mathbb{Z}_{> 0}, \qquad \widetilde{w}(e) := a_e \prod_{e' \in E_t \setminus \{e\}} b_{e'} \in \mathbb{Z}_{\ge 0}, \qquad D := \prod_{t=1}^N D_t.$$
Then $\widetilde{w}(e) / D_t = a_e / b_e = p(e)$ for every $e \in E_t$. For each layer $t \in \{1, \dots, N\}$ and bit $\sigma \in \{0, 1\}$, define the integer transition matrix $\widetilde{M}_t(\sigma) \in \mathbb{Z}_{\ge 0}^{V_{t-1} \times V_t}$ and total layer matrix $P_t$ by
$$\bigl(\widetilde{M}_t(\sigma)\bigr)_{u, v} := \sum_{\substack{e \in E_t :\, \mathrm{src}(e) = u,\, \mathrm{dst}(e) = v \\ b(e) = \sigma}} \widetilde{w}(e), \qquad P_t := \widetilde{M}_t(0) + \widetilde{M}_t(1).$$
By stochasticity of $S$, every row of $P_t$ sums to $D_t$: $P_t \mathbf{1}_{V_t} = D_t \mathbf{1}_{V_{t-1}}$. Let $\pi_0 = (1) \in \mathbb{Z}^{1 \times V_0}$ be the row indicator of $v_{\mathrm{start}}$. For each block $i \in \{1, \dots, n\}$ and $x = (x_1, \dots, x_k) \in \{0, 1\}^k$, let
$$\widetilde{M}^{(i)}(x) := \widetilde{M}_{(i-1)k+1}(x_1) \, \widetilde{M}_{(i-1)k+2}(x_2) \cdots \widetilde{M}_{ik}(x_k) \in \mathbb{Z}_{\ge 0}^{V_{(i-1)k} \times V_{ik}}.$$
Then for every $y = (y_1, \dots, y_n) \in (\{0, 1\}^k)^n$, the scaled joint probability $\widetilde{f}_S(y) := D \cdot \Pr[S(U) = y] \in \mathbb{Z}_{\ge 0}$ equals
$$\widetilde{f}_S(y) = \pi_0 \, \widetilde{M}^{(1)}(y_1) \, \widetilde{M}^{(2)}(y_2) \cdots \widetilde{M}^{(n)}(y_n) \, \mathbf{1}_{V_N}.$$

Crucially, to place our decision problems in $\mathsf{C_=L}$ we do **not** even need to precompute the binary digits of $D_t$ or $\widetilde{w}(e)$ in $\mathsf{FL}$ (avoiding any appeal to iterated integer multiplication in $\mathsf{TC}^0$):

**Lemma 3.1 (Elementary $\#\mathsf{L}$ Branching Subroutines).** In $O(\log L)$ worktape bits and polynomial time, an $\mathsf{NL}$ machine with read-only access to the binary encoding of $S$ can execute the following subroutines whose exact accepting path counts are:
1. `BranchInt(x)` (for any $B$-bit integer $x = \sum_{j=0}^{B-1} c_j 2^j \in \mathbb{Z}_{\ge 0}$ on the input tape): nondeterministically guess $j \in \{0, \dots, B - 1\}$ with $c_j = 1$ (reject if none exists), then perform $j$ consecutive $2$-way nondeterministic choices. Exact accepting paths: $\sum_{j : c_j = 1} 2^j = x$. Space: $O(\log B)$.
2. `BranchWeight(t, e)` (for $t \in \{1, \dots, N\}$ and $e \in E_t$): execute `BranchInt(a_e)` followed sequentially by `BranchInt(b_{e'})` for every $e' \in E_t \setminus \{e\}$. Exact accepting paths: $a_e \prod_{e' \in E_t \setminus \{e\}} b_{e'} = \widetilde{w}(e)$. Space: $O(\log L)$.
3. `BranchLayerDenom(t)`: execute `BranchInt(b_{e'})` sequentially for all $e' \in E_t$. Exact accepting paths: $D_t$. Space: $O(\log L)$.
4. `BranchR()`: for $i = 2, \dots, n$ and $t = 1, \dots, (i - 1)k$, execute `BranchLayerDenom(t)`. Exact accepting paths: $R := \prod_{i=2}^n \prod_{t=1}^{(i-1)k} D_t$. Space: $O(\log L)$.

*Proof.* Serial composition of independent nondeterministic subroutines multiplies their accepting path counts, and every loop counter ($i, t, e', j$) uses $O(\log L)$ bits. $\square$

---

### 3.2 Proof of $\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT} \in \mathsf{C_=L}$

**Proposition 3.2.** $\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT} \in \mathsf{C_=L}$.

*Proof.* For each coordinate block $i \in \{1, \dots, n\}$, define
$$R_i := \prod_{t=1}^{(i-1)k} D_t \quad (R_1 := 1), \qquad Q_i := \prod_{t=(i-1)k+1}^{ik} D_t, \qquad R := \prod_{i=1}^n R_i,$$
noting that $\prod_{i=1}^n Q_i = D$. Let $\widetilde{\mu}_{i-1} := \pi_0 P_1 P_2 \cdots P_{(i-1)k} \in \mathbb{Z}_{\ge 0}^{1 \times V_{(i-1)k}}$ ($\widetilde{\mu}_0 := \pi_0$), and for every $y_i \in \{0, 1\}^k$ set
$$\widetilde{g}_i(y_i) := \widetilde{\mu}_{i-1} \, \widetilde{M}^{(i)}(y_i) \, \mathbf{1}_{V_{ik}} \in \mathbb{Z}_{\ge 0}.$$
By stochasticity of suffix layers ($P_t \mathbf{1}_{V_t} = D_t \mathbf{1}_{V_{t-1}}$), summing over all prefixes in layers $1, \dots, (i - 1)k$ and all suffixes in layers $ik + 1, \dots, N$ gives
$$\Pr[S(U)_i = y_i] = \frac{\pi_0 P_1 \cdots P_{(i-1)k} \, \widetilde{M}^{(i)}(y_i) \, P_{ik+1} \cdots P_N \mathbf{1}_{V_N}}{D} = \frac{\widetilde{\mu}_{i-1} \, \widetilde{M}^{(i)}(y_i) \, \mathbf{1}_{V_{ik}}}{R_i Q_i} = \frac{\widetilde{g}_i(y_i)}{R_i Q_i}.$$
Now set, for every $y = (y_1, \dots, y_n) \in (\{0, 1\}^k)^n$,
$$F(y) := (R \cdot D) \Pr[S(U) = y] = R \cdot \widetilde{f}_S(y) \in \mathbb{Z}_{\ge 0}, \qquad G(y) := (R \cdot D) \prod_{i=1}^n \Pr[S(U)_i = y_i] = \prod_{i=1}^n \widetilde{g}_i(y_i) \in \mathbb{Z}_{\ge 0}.$$
Consider the nonnegative integer $L_2$-squared discrepancy
$$\Delta_{\mathrm{ind}} := \sum_{y \in (\{0, 1\}^k)^n} \bigl(F(y) - G(y)\bigr)^2 = \underbrace{R^2 \sum_y \widetilde{f}_S(y)^2}_{T_1} + \underbrace{\prod_{i=1}^n \sum_{y_i \in \{0, 1\}^k} \widetilde{g}_i(y_i)^2}_{T_3} - \underbrace{2 R \sum_y \widetilde{f}_S(y) \prod_{i=1}^n \widetilde{g}_i(y_i)}_{T_2}.$$
Because $F(y), G(y) \in \mathbb{Z}$ for all $y$, we have $S \in \mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT}$ if and only if $F(y) = G(y)$ for all $y$, if and only if $\Delta_{\mathrm{ind}} = 0$, if and only if $T_1 + T_3 = T_2$.

We exhibit three clocked $\mathsf{NL}$ machines $M_1^{\mathrm{ind}}, M_2^{\mathrm{ind}}, M_3^{\mathrm{ind}}$ whose exact accepting path counts equal $T_1, T_2, T_3$:

1. **Machine $M_1^{\mathrm{ind}}$ (accepting paths $= T_1$):** Run `BranchR()` twice (factor $R^2$). Set $(u, u') := (v_{\mathrm{start}}, v_{\mathrm{start}})$. For $t = 1, \dots, N$: guess a bit $\sigma \in \{0, 1\}$; guess $e = (u, v) \in E_t$ with $b(e) = \sigma$ and run `BranchWeight(t, e)`; guess $e' = (u', v') \in E_t$ with $b(e') = \sigma$ and run `BranchWeight(t, e')`; update $(u, u') := (v, v')$. Accept.
   - *Count:* For each fixed $y = (\sigma_1, \dots, \sigma_N)$, the two walks independently sum over all $y$-labeled paths in $S$, contributing $\widetilde{f}_S(y) \cdot \widetilde{f}_S(y) = \widetilde{f}_S(y)^2$. Multiplying by $R^2$ and summing over $y$ yields $T_1$.

2. **Machine $M_3^{\mathrm{ind}}$ (accepting paths $= T_3$):** For $i = 1, \dots, n$:
   - Run an unconstrained walk $u$ from $v_{\mathrm{start}}$ through layers $t = 1, \dots, (i - 1)k$ (guessing any outgoing edge $e = (u, v) \in E_t$ ignoring $b(e)$ and running `BranchWeight(t, e)`), ending at $u \in V_{(i-1)k}$.
   - Holding $u$, run a second independent unconstrained walk $u'$ from $v_{\mathrm{start}}$ through layers $t = 1, \dots, (i - 1)k$, ending at $u' \in V_{(i-1)k}$.
   - Across block $i$ ($j = 1, \dots, k$, $t = (i - 1)k + j$): guess $\sigma \in \{0, 1\}$, advance $u$ along an edge $e \in E_t$ with $b(e) = \sigma$ running `BranchWeight(t, e)`, and advance $u'$ along an edge $e' \in E_t$ with $b(e') = \sigma$ running `BranchWeight(t, e')`.
   - Accept after $i = n$.
   - *Count:* For fixed $i$ and $y_i \in \{0, 1\}^k$, summing over $u, u' \in V_{(i-1)k}$ and the ending vertices in $V_{ik}$ yields
     $$\Bigl(\sum_{u, v} \widetilde{\mu}_{i-1}(u) \, \widetilde{M}^{(i)}(y_i)_{u, v}\Bigr)\Bigl(\sum_{u', v'} \widetilde{\mu}_{i-1}(u') \, \widetilde{M}^{(i)}(y_i)_{u', v'}\Bigr) = \widetilde{g}_i(y_i)^2.$$
     Summing over $y_i$ gives $\sum_{y_i} \widetilde{g}_i(y_i)^2$; the serial loop over $i = 1, \dots, n$ multiplies these factors to give $T_3$.

3. **Machine $M_2^{\mathrm{ind}}$ (accepting paths $= T_2$):** Branch $2$ ways (factor $2$), then run `BranchR()` (factor $R$). Initialize $u := v_{\mathrm{start}}$. For $i = 1, \dots, n$:
   - Holding walk 1's state $u \in V_{(i-1)k}$, run a fresh unconstrained prefix walk $u'$ from $v_{\mathrm{start}}$ through layers $t = 1, \dots, (i - 1)k$ (running `BranchWeight(t, e')` at each step), reaching $u' \in V_{(i-1)k}$.
   - Across block $i$ ($j = 1, \dots, k$, $t = (i - 1)k + j$): guess $\sigma \in \{0, 1\}$, advance $u$ along an edge $e \in E_t$ with $b(e) = \sigma$ running `BranchWeight(t, e)`, and advance $u'$ along an edge $e' \in E_t$ with $b(e') = \sigma$ running `BranchWeight(t, e')`.
   - Carry $u \in V_{ik}$ to block $i + 1$ and discard $u' \in V_{ik}$.
   - Accept after $i = n$.
   - *Count:* Fixing $y = (y_1, \dots, y_n)$, walk 1 traces a continuous $y$-labeled path from $v_{\mathrm{start}}$ to $V_N$, summing to $\widetilde{f}_S(y)$, while in each block $i$ walk 2 independently runs an unconstrained prefix to $V_{(i-1)k}$ followed by a $y_i$-labeled block to $V_{ik}$, summing to $\widetilde{g}_i(y_i)$. Multiplying by $2 R$ and summing over $y$ yields $T_2$.

Each machine uses $O(\log L)$ worktape bits (storing indices $i, j, t$, bit $\sigma$, at most two current vertices and edge pointers, plus the $O(\log L)$ space of Lemma 3.1) and polynomial time. Combining $M_1^{\mathrm{ind}}$ and $M_3^{\mathrm{ind}}$ with a 2-way root branch gives a single $\#\mathsf{L}$ machine $M_A^{\mathrm{ind}}$ with $\#\text{acc}(M_A^{\mathrm{ind}}) = T_1 + T_3$, and taking $M_B^{\mathrm{ind}} := M_2^{\mathrm{ind}}$ yields $S \in \mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT} \iff \#\text{acc}(M_A^{\mathrm{ind}}) = \#\text{acc}(M_B^{\mathrm{ind}})$. Thus $\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT} \in \mathsf{C_=L}$. $\square$

---

### 3.3 Proof of $\mathsf{LOGSPACE\text{-}EXCHANGEABLE} \in \mathsf{C_=L}$

**Proposition 3.3.** $\mathsf{LOGSPACE\text{-}EXCHANGEABLE} \in \mathsf{C_=L}$.

*Proof.* If $n = 1$, every $(k, 1)$-sampler is trivially exchangeable. Assume $n \ge 2$, and for $i \in \{1, \dots, n - 1\}$ let $\tau_i = (i, i + 1) \in S_n$ be the adjacent transposition swapping coordinates $i$ and $i + 1$. Since $H := \{\pi \in S_n : \forall y \in (\{0, 1\}^k)^n,\; \Pr[S(U) = y] = \Pr[S(U) = \pi(y)]\}$ is closed under composition (hence a subgroup of the finite group $S_n$) and $\{\tau_1, \dots, \tau_{n-1}\}$ generates $S_n$, we have
$$S \in \mathsf{LOGSPACE\text{-}EXCHANGEABLE} \iff \forall i \in \{1, \dots, n - 1\},\; \forall y \in (\{0, 1\}^k)^n,\; \widetilde{f}_S(y) = \widetilde{f}_S(\tau_i(y)).$$
Because each $\tau_i$ is a bijection on $(\{0, 1\}^k)^n$, $\sum_y \widetilde{f}_S(\tau_i(y))^2 = \sum_y \widetilde{f}_S(y)^2$. Hence the nonnegative integer $L_2$-squared discrepancy
$$\Delta_{\mathrm{exch}} := \sum_{i=1}^{n-1} \sum_{y \in (\{0, 1\}^k)^n} \bigl(\widetilde{f}_S(y) - \widetilde{f}_S(\tau_i(y))\bigr)^2 = 2 \Biggl(\underbrace{(n - 1) \sum_{y} \widetilde{f}_S(y)^2}_{A_{\mathrm{exch}}} - \underbrace{\sum_{i=1}^{n-1} \sum_{y} \widetilde{f}_S(y) \, \widetilde{f}_S(\tau_i(y))}_{B_{\mathrm{exch}}}\Biggr)$$
satisfies $S \in \mathsf{LOGSPACE\text{-}EXCHANGEABLE} \iff \Delta_{\mathrm{exch}} = 0 \iff A_{\mathrm{exch}} = B_{\mathrm{exch}}$.

We exhibit two clocked $\mathsf{NL}$ machines $M_A^{\mathrm{exch}}, M_B^{\mathrm{exch}}$ with exact accepting path counts $A_{\mathrm{exch}}$ and $B_{\mathrm{exch}}$:

1. **Machine $M_A^{\mathrm{exch}}$ (accepting paths $= A_{\mathrm{exch}}$):** Nondeterministically guess $i \in \{1, \dots, n - 1\}$, then run two bit-synchronized walks from $(v_{\mathrm{start}}, v_{\mathrm{start}})$ through layers $t = 1, \dots, N$ (identical to the walk phase of $M_1^{\mathrm{ind}}$), and accept. Exact accepting path count: $(n - 1) \sum_y \widetilde{f}_S(y)^2 = A_{\mathrm{exch}}$.

2. **Machine $M_B^{\mathrm{exch}}$ (accepting paths $= B_{\mathrm{exch}}$):**
   - **Step 1:** Nondeterministically guess $i \in \{1, \dots, n - 1\}$.
   - **Step 2 (Prefix blocks $1, \dots, i - 1$):** Run two bit-synchronized walks from $(v_{\mathrm{start}}, v_{\mathrm{start}})$ through layers $t = 1, \dots, (i - 1)k$, ending at $(u, u') \in V_{(i-1)k}^2$.
   - **Step 3 (Cross-block swap on blocks $i$ and $i + 1$):** Nondeterministically guess boundary states $v, v' \in V_{ik}$ and $z, z' \in V_{(i+1)k}$.
     - *Phase 3a (matching $y_i$):* Set $(a, b) := (u, v')$. For $j = 1, \dots, k$, set $t_1 := (i - 1)k + j$ and $t_2 := ik + j$; guess $\sigma \in \{0, 1\}$, advance $a$ along an edge $e \in E_{t_1}$ with $b(e) = \sigma$ running `BranchWeight(t_1, e)`, and advance $b$ along an edge $e' \in E_{t_2}$ with $b(e') = \sigma$ running `BranchWeight(t_2, e')`. After $j = k$, **verify $a = v$ and $b = z'$** (reject otherwise).
     - *Phase 3b (matching $y_{i+1}$):* Set $(a, b) := (v, u')$. For $j = 1, \dots, k$, set $t_1 := ik + j$ and $t_2 := (i - 1)k + j$; guess $\sigma \in \{0, 1\}$, advance $a$ along an edge $e \in E_{t_1}$ with $b(e) = \sigma$ running `BranchWeight(t_1, e)`, and advance $b$ along an edge $e' \in E_{t_2}$ with $b(e') = \sigma$ running `BranchWeight(t_2, e')`. After $j = k$, **verify $a = z$ and $b = v'$** (reject otherwise).
   - **Step 4 (Suffix blocks $i + 2, \dots, n$):** Starting from $(z, z') \in V_{(i+1)k}^2$, run two bit-synchronized walks through layers $t = (i + 1)k + 1, \dots, N$, and accept.

   - *Exact Path Count Verification:* For any fixed $i \in \{1, \dots, n - 1\}$ and any bit sequence $y = (y_{<i}, y_i, y_{i+1}, y_{>i+1}) \in (\{0, 1\}^k)^n$ guessed across Steps 2, 3a, 3b, 4, let $\widetilde{\alpha}_u(y_{<i})$ denote the entry $(\pi_0 \widetilde{M}^{(1)}(y_1) \cdots \widetilde{M}^{(i-1)}(y_{i-1}))_u$ and $\widetilde{\beta}_z(y_{>i+1})$ denote $(\widetilde{M}^{(i+2)}(y_{i+2}) \cdots \widetilde{M}^{(n)}(y_n) \mathbf{1}_{V_N})_z$. Fixing $(u, u', v, v', z, z')$, the four phases contribute multiplicatively:
     $$\bigl(\widetilde{\alpha}_u(y_{<i}) \, \widetilde{\alpha}_{u'}(y_{<i})\bigr) \cdot \bigl(\widetilde{M}^{(i)}(y_i)_{u, v} \, \widetilde{M}^{(i+1)}(y_i)_{v', z'}\bigr) \cdot \bigl(\widetilde{M}^{(i+1)}(y_{i+1})_{v, z} \, \widetilde{M}^{(i)}(y_{i+1})_{u', v'}\bigr) \cdot \bigl(\widetilde{\beta}_z(y_{>i+1}) \, \widetilde{\beta}_{z'}(y_{>i+1})\bigr).$$
     Regrouping unprimed and primed factors and summing over all $(u, v, z) \in V_{(i-1)k} \times V_{ik} \times V_{(i+1)k}$ and independently over all $(u', v', z') \in V_{(i-1)k} \times V_{ik} \times V_{(i+1)k}$ yields
     $$\Bigl(\sum_{u, v, z} \widetilde{\alpha}_u(y_{<i}) \widetilde{M}^{(i)}(y_i)_{u, v} \widetilde{M}^{(i+1)}(y_{i+1})_{v, z} \widetilde{\beta}_z(y_{>i+1})\Bigr) \Bigl(\sum_{u', v', z'} \widetilde{\alpha}_{u'}(y_{<i}) \widetilde{M}^{(i)}(y_{i+1})_{u', v'} \widetilde{M}^{(i+1)}(y_i)_{v', z'} \widetilde{\beta}_{z'}(y_{>i+1})\Bigr)$$
     $$= \widetilde{f}_S(y) \cdot \widetilde{f}_S(\tau_i(y)).$$
     Summing over all $y$ and all $i = 1, \dots, n - 1$ gives $\#\text{acc}(M_B^{\mathrm{exch}}) = B_{\mathrm{exch}}$.

Both machines store $O(1)$ vertices ($u, u', v, v', z, z', a, b$), indices ($i, j, t$), and `BranchWeight` counters, using $O(\log L)$ space and polynomial time. Therefore $\mathsf{LOGSPACE\text{-}EXCHANGEABLE} \in \mathsf{C_=L}$. $\square$

**Remark 3.4 (Silent Layers and Validity Checking).**
1. *Silent layers:* Suppose $S$ has $L_{\mathrm{tot}} \ge kn$ total layers consisting of $kn$ emitting layers and $L_{\mathrm{tot}} - kn$ silent layers. Partition $\{1, \dots, L_{\mathrm{tot}}\}$ into $n$ contiguous block-segments $I_1 \sqcup I_2 \sqcup \dots \sqcup I_n$, where $I_1$ runs from layer $1$ through the $k$-th emitting layer, $I_i$ ($2 \le i \le n - 1$) runs from immediately after the $(i - 1)k$-th emitting layer through the $ik$-th emitting layer, and $I_n$ runs from immediately after the $(n - 1)k$-th emitting layer through layer $L_{\mathrm{tot}}$ (absorbing any trailing silent layers). Then $Q_i := \prod_{t \in I_i} D_t$ satisfies $\prod_{i=1}^n Q_i = \prod_{t=1}^{L_{\mathrm{tot}}} D_t = D$ identically, and $R_i := \prod_{t \in I_1 \cup \dots \cup I_{i-1}} D_t$. By the mixed-product identity
   $$\bigl(P_{\mathrm{sil}} M(0)\bigr)^{\otimes 2} + \bigl(P_{\mathrm{sil}} M(1)\bigr)^{\otimes 2} = (P_{\mathrm{sil}} \otimes P_{\mathrm{sil}})\bigl(M(0)^{\otimes 2} + M(1)^{\otimes 2}\bigr),$$
   any silent layer $t$ in $M_1^{\mathrm{ind}}, M_2^{\mathrm{ind}}, M_3^{\mathrm{ind}}, M_A^{\mathrm{exch}}, M_B^{\mathrm{exch}}$ simply advances walk 1 and walk 2 independently across $E_t$ (ignoring bits and running `BranchWeight(t, e)` and `BranchWeight(t, e')`). In Phase 3a/3b of $M_B^{\mathrm{exch}}$, segment $I_i$ and segment $I_{i+1}$ each have $k$ emitting layers possibly interleaved with silent layers (even in different numbers): for each $j = 1, \dots, k$, walk 1 first traverses its silent layers preceding the $j$-th emitting layer of its segment independently, walk 2 traverses its silent layers preceding the $j$-th emitting layer of its segment independently, and then both walks match the same guessed bit $\sigma \in \{0, 1\}$ on their $j$-th emitting layers (and any trailing silent layers of $I_n$ are traversed independently by both walks). Both $M_A^{\mathrm{exch}}$ and $M_B^{\mathrm{exch}}$ traverse every layer $t \in \{1, \dots, L_{\mathrm{tot}}\}$ exactly twice, preserving the common factor $D^2$. Hence Propositions 3.2 and 3.3 extend verbatim to silent-layer logspace samplers.
2. *Validity verification:* Verifying that an input multigraph $S$ is genuinely stochastic ($\forall t \in [L_{\mathrm{tot}}],\, \forall u \in V_{t-1},\; \sum_{e \text{ leaving } u} \widetilde{w}(e) = D_t$) is a polynomial conjunction of $\mathsf{C_=L}$ equalities, hence itself lies in $\mathsf{C_=L}$ (Lemma 6.1).

---

## 4. $\mathsf{C_=L}$-Hardness (Lower Bounds)

**Lemma 4.1 (Uniform-Out-Degree-2 Configuration DAG Normal Form).**
Let $\mathcal{L} \in \mathsf{C_=L}$. There is a deterministic logspace ($\mathsf{FL}$) reduction mapping each $x \in \{0, 1\}^*$ to:
1. A pair of layered DAGs $(G_1, t_1)$ and $(G_2, t_2)$ of equal depth $m = (|x| + 2)^d \ge 1$ (for a constant $d$ depending only on $\mathcal{L}$), each with a unique start vertex $s_j$ in layer $0$, every non-final vertex having out-degree $2$ with transition probabilities $(1/2, 1/2)$, and target vertices $t_j$ in layer $m$, such that
   $$x \in \mathcal{L} \iff p_1 = p_2, \qquad \text{where } p_j := \Pr[\text{random walk on } G_j \text{ reaches } t_j].$$
2. A single layered DAG $(G, A)$ of depth $M = m + 1 \ge 2$ with unique start vertex $s$, uniform out-degree $2$ with probabilities $(1/2, 1/2)$, and target subset $A \subseteq V_M(G)$ such that
   $$x \in \mathcal{L} \iff p = \frac{1}{2}, \qquad \text{where } p := \Pr[\text{random walk on } G \text{ reaches } A].$$

*Proof.* By definition of $\mathsf{C_=L}$, there exist clocked $\mathsf{NL}$ machines $N_1, N_2$ (halting within $m = (|x| + 2)^d \ge 1$ steps on all branches, using $O(\log(|x| + 2))$ worktape bits) such that $x \in \mathcal{L} \iff \#\text{acc}_{N_1}(x) = \#\text{acc}_{N_2}(x)$. Without loss of generality each $N_j$ has a unique start configuration $c_{\mathrm{start}}^{(j)}$, unique halting accepting/rejecting configurations $c_{\mathrm{acc}}^{(j)}, c_{\mathrm{rej}}^{(j)}$, and every non-halting configuration has $1$ or $2$ ordered successors.

For $j \in \{1, 2\}$, define $G_j$ with layer $0 = \{(c_{\mathrm{start}}^{(j)}, 0)\}$ and layer $t = \mathcal{C}_j(x) \times \{t\}$ ($1 \le t \le m$), where $\mathcal{C}_j(x)$ is the polynomial-size configuration space of $N_j$ on $x$. From each $(c, t - 1)$ ($1 \le t \le m$), attach two outgoing edges of probability $1/2$ each:
- if $c$ has $2$ successors $c^{(0)}, c^{(1)}$: edges to $(c^{(0)}, t)$ and $(c^{(1)}, t)$;
- if $c$ has $1$ successor $c'$: one edge to $(c', t)$ and one edge to $(c_{\mathrm{rej}}^{(j)}, t)$;
- if $c = c_{\mathrm{acc}}^{(j)}$: one edge to $(c_{\mathrm{acc}}^{(j)}, t)$ and one edge to $(c_{\mathrm{rej}}^{(j)}, t)$;
- if $c = c_{\mathrm{rej}}^{(j)}$ (or $c$ is a dead-end $0$-successor non-halting configuration): two parallel edges to $(c_{\mathrm{rej}}^{(j)}, t)$.

Set $t_j := (c_{\mathrm{acc}}^{(j)}, m)$. Every accepting computation path of $N_j$ halting at step $t_0 \le m$ has probability $2^{-t_0}$ to reach $(c_{\mathrm{acc}}^{(j)}, t_0)$ and then has a unique continuation along the `acc`-branch to $(c_{\mathrm{acc}}^{(j)}, m)$ of probability $2^{-(m - t_0)}$, contributing **exactly** $2^{-m}$ regardless of $t_0$. Since distinct accepting computation paths of $N_j$ produce distinct walks in $G_j$ reaching $t_j$, each of probability $2^{-m}$, we obtain $p_j = \#\text{acc}_{N_j}(x) / 2^m$. Thus $p_1 = p_2 \iff \#\text{acc}_{N_1}(x) = \#\text{acc}_{N_2}(x) \iff x \in \mathcal{L}$.

For Part (2) (Watson's `Equ` construction), let $G$ start at $s$ in layer $0$, branch with probability $1/2$ to $s_1$ and $1/2$ to $s_2$ at layer $1$, and then follow $G_1$ and $G_2$ disjointly through layers $2, \dots, M = m + 1$. Set $A := \{t_1\} \cup (V_m(G_2) \setminus \{t_2\})$. Then
$$p = \Pr[G \text{ reaches } A] = \frac{1}{2} p_1 + \frac{1}{2}(1 - p_2) = \frac{1}{2} + \frac{p_1 - p_2}{2},$$
so $p = 1/2 \iff p_1 = p_2 \iff x \in \mathcal{L}$. Both constructions are clearly computable in $\mathsf{FL}$. $\square$

---

**Proposition 4.2 ($\mathsf{C_=L}$-Hardness of Full Independence with Out-Degree $\le 2$ and Weights $\{1/2, 1\}$).**
For every fixed $k \ge 1$, $\mathsf{LOGSPACE\text{-}FULLY\text{-}INDEPENDENT}$ restricted to strict Moore/Mealy $(k, n)$-samplers without silent layers, with out-degree $\le 2$ and probabilities in $\{1/2, 1\}$, is $\mathsf{C_=L}$-hard under $\le_m^{\mathsf{L}}$.

*Proof.* Given $\mathcal{L} \in \mathsf{C_=L}$ and $x$, obtain $(G_1, t_1), (G_2, t_2)$ of depth $m$ from Lemma 4.1(1). Construct a strict Moore (hence Mealy) $(k, n)$-sampler $S_{\mathrm{ind}}$ with $n = m + 2$ coordinates in $\{0, 1\}^k$:
- *Coordinate $1$:* Bit $1$ transitions from $v_{\mathrm{start}}$ with probability $1/2$ to $(s_1, 0)$ (vertex labeled $0$) and probability $1/2$ to $(s_2, 1)$ (vertex labeled $1$). Bits $2, \dots, k$ (if $k > 1$) advance deterministically (prob $1$) outputting $0$.
- *Coordinates $2, \dots, m + 1$:* In coordinate $r = t + 1$ ($1 \le t \le m$), bit $1$ executes step $t$ of $G_1$ and $G_2$ in disjoint vertex sets with **every vertex labeled $0$** (out-degree $2$, probabilities $1/2$). Bits $2, \dots, k$ advance deterministically outputting $0$.
- *Coordinate $m + 2$:* Bit $1$ maps $t_1, t_2$ deterministically (prob $1$) to $\mathrm{out}_1$ (labeled $1$) and all other layer-$m$ vertices of $G_1, G_2$ deterministically to $\mathrm{out}_0$ (labeled $0$). Bits $2, \dots, k$ output $0$ deterministically.

Coordinates $D_2, \dots, D_{m+1}$ are constant $0^k$, hence independent of all other coordinates. Coordinate $D_1$ takes $00^{k-1}$ and $10^{k-1}$ with probability $1/2$ each; conditioned on $D_1 = 00^{k-1}$ (resp. $10^{k-1}$), $D_{m+2}$ equals $10^{k-1}$ with probability $p_1$ (resp. $p_2$) and $0^k$ otherwise. Hence
$$S_{\mathrm{ind}}(U) \text{ is fully independent} \iff D_1 \perp D_{m+2} \iff p_1 = p_2 \iff x \in \mathcal{L}.$$
The reduction runs in $\mathsf{FL}$. $\square$

---

**Proposition 4.3 (Simultaneous $\mathsf{C_=L}$-Hardness of Full Independence and Exchangeability Under Identical Marginals).**
For every fixed $k \ge 1$, there is an $\mathsf{FL}$ reduction from any $\mathcal{L} \in \mathsf{C_=L}$ to strict Moore/Mealy $(k, n)$-samplers $S_{\mathrm{both}}$ (without silent layers) whose $n$ coordinate marginals are always identically distributed, such that:
- $x \in \mathcal{L} \implies S_{\mathrm{both}}(U)$ is i.i.d. (and literally uniform over $\{0, 1\}^n$ when $k = 1$), hence **both** fully independent and exchangeable;
- $x \notin \mathcal{L} \implies S_{\mathrm{both}}(U)$ is **neither** fully independent **nor** exchangeable.
Furthermore, $S_{\mathrm{both}}$ uses probabilities in $\{1/4, 1/2, 1\}$ for $k = 1$, and has out-degree $\le 2$ with probabilities strictly in $\{1/2, 1\}$ for every $k \ge 2$.

*Proof.* Given $x$, obtain $(G, A)$ of depth $M = m + 1 \ge 2$ with $p := \Pr[G \text{ reaches } A]$ from Lemma 4.1(2) ($p = 1/2 \iff x \in \mathcal{L}$). Set $n := M + 2 \ge 4$.
- *Case $k = 1$:* Build $S_{\mathrm{both}}$ with $M + 2$ layers:
  - Layers $t = 1, \dots, M$: vertex set $V_t = V_t(G) \times \{0, 1\}$, where $(v, c)$ has bit label $c$. From each vertex in layer $t - 1$ (start $s$ if $t = 1$, or $(u, c)$ if $t \ge 2$), for each of the $2$ outgoing edges $(u, v)$ of $G$ and each $c' \in \{0, 1\}$, add an edge to $(v, c')$ with probability $1/4$.
  - Layer $M + 1$: vertices $\{0, 1\}^2$ encoding $(b, r)$ with bit label $r$. From $(v, c) \in V_M$, set $b := \mathbf{1}[v \in A]$ and transition with probability $1/2$ to $(b, 0)$ and probability $1/2$ to $(b, 1)$.
  - Layer $M + 2$: vertices $\{\mathrm{out}_0, \mathrm{out}_1\}$ with bit labels $0, 1$. From $(b, r)$, transition deterministically (prob $1$) to $\mathrm{out}_{r \oplus b}$.
  The output distribution is $(D_1, \dots, D_M, D_{M+1}, D_{M+2}) = (c_1, \dots, c_M, r, r \oplus b)$, where $c_1, \dots, c_M, r \sim \mathrm{Ber}(1/2)$ are i.i.d. and independent of $b \sim \mathrm{Ber}(p)$.
- *Case $k \ge 2$:* Build $S_{\mathrm{both}}$ with out-degree $\le 2$ and probabilities in $\{1/2, 1\}$:
  - In coordinate $t \in \{1, \dots, M\}$: bit $1$ flips a fair coin $c_t \in \{0, 1\}$ (prob $1/2$, keeping $G$'s state $u$ unchanged); bit $2$ advances $G$ by step $t$ (prob $1/2$ per edge, forgetting $c_t$ and outputting $0$); bits $3, \dots, k$ advance deterministically outputting $0$.
  - In coordinate $M + 1$: bit $1$ sets $b := \mathbf{1}[v \in A]$, flips a fair coin $r \in \{0, 1\}$ (prob $1/2$), outputs $r$, and stores $(b, r)$; bits $2, \dots, k$ output $0$ deterministically.
  - In coordinate $M + 2$: bit $1$ outputs $r \oplus b$ deterministically; bits $2, \dots, k$ output $0$ deterministically.
  Here every coordinate has the form $(X_i, 0, \dots, 0)$ with $(X_1, \dots, X_{M+2}) = (c_1, \dots, c_M, r, r \oplus b)$.

*Verification (for all $k \ge 1$):*
- Since $r \sim \mathrm{Ber}(1/2)$ is independent of $b$, $r \oplus b \sim \mathrm{Ber}(1/2)$ for every $p \in [0, 1]$. Thus all $n$ marginals $D_1, \dots, D_n$ are identically distributed regardless of $p$.
- If $x \in \mathcal{L}$, then $p = 1/2$, so $c_1, \dots, c_M, r, b$ are $M + 2$ i.i.d. $\mathrm{Ber}(1/2)$ bits; since $(r, b) \mapsto (r, r \oplus b)$ is a bijection on $\{0, 1\}^2$, $(X_1, \dots, X_{M+2}) \sim \mathrm{Unif}(\{0, 1\}^{M+2})$. Thus $S_{\mathrm{both}}(U)$ is i.i.d. (and uniform when $k = 1$), hence both fully independent and exchangeable.
- If $x \notin \mathcal{L}$, then $p \neq 1/2$:
  - $\Pr[X_{M+1} = 1, X_{M+2} = 1] = \Pr[r = 1, b = 0] = \frac{1 - p}{2} \neq \frac{1}{4} = \Pr[X_{M+1} = 1]\Pr[X_{M+2} = 1]$, so $D_{M+1}$ and $D_{M+2}$ are not independent; hence $S_{\mathrm{both}}(U)$ is **not** fully independent.
  - Comparing $(X_M, X_{M+1}, X_{M+2})$ before and after the adjacent transposition $\tau_M = (M, M + 1)$:
    $$\Pr[(X_M, X_{M+1}, X_{M+2}) = (1, 0, 1)] = \Pr[c_M = 1]\Pr[r = 0, b = 1] = \frac{p}{4},$$
    $$\Pr[(X_M, X_{M+1}, X_{M+2}) = (0, 1, 1)] = \Pr[c_M = 0]\Pr[r = 1, b = 0] = \frac{1 - p}{4} \neq \frac{p}{4},$$
    so $S_{\mathrm{both}}(U)$ is **not** exchangeable.

The reduction is manifestly computable in $\mathsf{FL}$. $\square$

*Proof of Theorems 1 and 2.* Immediate from Propositions 3.2, 3.3, 4.2, and 4.3. $\square$

---

## 5. Sequential Complexity, Exact Bit-Lengths, and Lexicographically First Witness Search (Theorem 3)

### 5.1 Fast Sequential Evaluation Without Division

Let $S$ be a logspace $(k, n)$-sampler of width $w$ and total input bit-length $L$. Recall the cleared-denominator layer matrices $\widetilde{M}_t(0), \widetilde{M}_t(1) \in \mathbb{Z}_{\ge 0}^{V_{t-1} \times V_t}$, $P_t = \widetilde{M}_t(0) + \widetilde{M}_t(1)$, and $D_t = \prod_{e \in E_t} b_e$. Since the sum of bit-lengths of all denominators $b_e$ across the entire input is at most $L$, we have the global bound
$$D = \prod_{t=1}^N D_t \le 2^L, \qquad R_i = \prod_{t=1}^{(i-1)k} D_t \le D \le 2^L, \qquad R = \prod_{i=1}^n R_i \le 2^{n L}.$$

For any matrix $X \in \mathbb{Z}^{V_{t-1} \times V_{t-1}}$ and any fixed bit restriction $B_t \subseteq \{0, 1\}$ (either $\{0, 1\}$ unrestricted, or $\{\sigma\}$ when bit $t$ is fixed to $\sigma$), define the bilinear update
$$\mathcal{F}_t(X; B_t) := \sum_{\sigma \in B_t} \widetilde{M}_t(\sigma)^T X \widetilde{M}_t(\sigma), \qquad \mathcal{B}_t(Y; B_t) := \sum_{\sigma \in B_t} \widetilde{M}_t(\sigma) Y \widetilde{M}_t(\sigma)^T,$$
each costing $O(w^3)$ exact integer operations!

**1. Full Independence ($O(k n w^3)$ integer ops, $O(n L)$-bit integers).**
For any prefix $p = (p_1, \dots, p_r) \in \{0, 1\}^r$ ($0 \le r \le N$), set $B_t := \{p_t\}$ for $t \le r$ and $B_t := \{0, 1\}$ for $t > r$.
- Precompute the unrestricted marginal entry vectors $\widetilde{\mu}_0 = \pi_0$, $\widetilde{\mu}_i = \widetilde{\mu}_{i-1} P_{(i-1)k+1} \cdots P_{ik}$ and $R = \prod_{i=1}^n R_i$ in $O(k n w^2)$ ops. Every entry of $\widetilde{\mu}_i$ is at most $R_{i+1} \le 2^L$.
- *Restricted Term 1:* Propagate $A_0 = (1)$, $A_t = \mathcal{F}_t(A_{t-1}; B_t)$ for $t = 1, \dots, N$; then $\sum_{y \text{ ext } p} \widetilde{f}_S(y)^2 = \mathbf{1}^T A_N \mathbf{1} \le D^2 \le 2^{2 L}$, so $T_1(p) = R^2 (\mathbf{1}^T A_N \mathbf{1}) \le 2^{(2n + 2) L}$.
- *Restricted Term 3:* For each block $i = 1, \dots, n$, set $X_0 = \widetilde{\mu}_{i-1}^T \widetilde{\mu}_{i-1}$ and propagate $X_j = \mathcal{F}_{(i-1)k+j}(X_{j-1}; B_{(i-1)k+j})$ for $j = 1, \dots, k$; then $\sum_{y_i \text{ ext } p_i} \widetilde{g}_i(y_i)^2 = \mathbf{1}^T X_k \mathbf{1} \le (R_i Q_i)^2 \le 2^{2 L}$, and multiplying over $i = 1, \dots, n$ gives $T_3(p) \le 2^{2 n L}$.
- *Restricted Term 2:* Propagate $Y_0 = (1)$ across blocks $i = 1, \dots, n$: inside block $i$, apply $Y_t = \mathcal{F}_t(Y_{t-1}; B_t)$; at each boundary $t = ik$ ($i < n$), replace $Y_{ik} \leftarrow (Y_{ik} \mathbf{1}_{V_{ik}}) \, \widetilde{\mu}_i$ (collapsing the second coordinate and reinitializing it to $\widetilde{\mu}_i$). Since $\sum_y \widetilde{f}_S(y) \prod_{i=1}^n \widetilde{g}_i(y_i) \le (\sum_y \widetilde{f}_S(y)) \prod_{i=1}^n (\sum_{y_i} \widetilde{g}_i(y_i)) = D \cdot (R D) = R D^2$, we have $T_2(p) = 2 R (\mathbf{1}^T Y_N \mathbf{1}) \le 2 R^2 D^2 \le 2 \cdot 2^{(2n + 2) L}$.

Every intermediate integer has at most $2(n + 1) L + 2 = O(n L)$ bits, and computing $\Delta_{\mathrm{ind}}(p) = T_1(p) + T_3(p) - T_2(p) = \sum_{y \text{ ext } p} (F(y) - G(y))^2$ takes $O(k n w^3)$ integer operations.

**2. Exchangeability ($O(n k w^5)$ integer ops, $O(L)$-bit integers).**
- *Unrestricted decision:* Run one forward sweep $A_0 = (1)$, $A_t = \mathcal{F}_t(A_{t-1}; \{0, 1\})$ ($t = 1, \dots, N$) and one backward sweep $B_N = \mathbf{1}\mathbf{1}^T$, $B_{t-1} = \mathcal{B}_t(B_t; \{0, 1\})$ ($t = N, \dots, 1$) in $O(k n w^3)$ ops; note $\sum_y \widetilde{f}_S(y)^2 = \mathbf{1}^T A_N \mathbf{1}$.
  For each adjacent swap $i \in \{1, \dots, n - 1\}$, compute the 4-index cross-block tensor
  $$T^{(i)}_{(a, b), (c, d)} := \sum_{x \in \{0, 1\}^k} \widetilde{M}^{(i)}(x)_{a, c} \, \widetilde{M}^{(i+1)}(x)_{b, d} \qquad (a \in V_{(i-1)k},\; b, c \in V_{ik},\; d \in V_{(i+1)k})$$
  by running, for each of the $\le w^2$ basis pairs $(a, b) \in V_{(i-1)k} \times V_{ik}$, the $k$-step matrix recurrence $H^{(a, b)}_0 = e_a e_b^T$ and
  $$H^{(a, b)}_j = \widetilde{M}_{(i-1)k+j}(0)^T H^{(a, b)}_{j-1} \widetilde{M}_{ik+j}(0) + \widetilde{M}_{(i-1)k+j}(1)^T H^{(a, b)}_{j-1} \widetilde{M}_{ik+j}(1) \qquad (j = 1, \dots, k).$$
  Each step costs $O(w^3)$ ops per pair $(a, b)$, totaling $O(k w^5)$ ops per swap $i$. Then contract
  $$U_{u', v, v', z'} := \sum_{u \in V_{(i-1)k}} (A_{(i-1)k})_{u, u'} \, T^{(i)}_{(u, v'), (v, z')}, \qquad W_{u', v, v', z'} := \sum_{z \in V_{(i+1)k}} T^{(i)}_{(u', v), (v', z)} \, (B_{(i+1)k})_{z, z'}$$
  in $O(w^5)$ ops each, so that $\sum_y \widetilde{f}_S(y) \widetilde{f}_S(\tau_i(y)) = \sum_{u', v, v', z'} U_{u', v, v', z'} W_{u', v, v', z'}$ and $\Delta_i = 2(\mathbf{1}^T A_N \mathbf{1} - \sum U W)$. Total time over all $i = 1, \dots, n - 1$: $O(n k w^5)$ integer ops! Every entry of $A_t, B_t, T^{(i)}, U, W, \Delta_i$ is nonnegative and bounded by $D^2 \le 2^{2 L}$, hence has at most $2 L + O(\log n) = O(L)$ bits.

- *Prefix-restricted discrepancy $\Delta_i(p) := \sum_{y \text{ ext } p} (\widetilde{f}_S(y) - \widetilde{f}_S(\tau_i(y)))^2$:* For a fixed swap $i$ and prefix $p \in \{0, 1\}^r$, notice that $\tau_i$ need not preserve $\{y : y \text{ ext } p\}$, so we evaluate all three terms explicitly:
  $$\Delta_i(p) = \sum_{y \text{ ext } p} \widetilde{f}_S(y)^2 + \sum_{z \text{ ext } \tau_i(p)} \widetilde{f}_S(z)^2 - 2 \sum_{y \text{ ext } p} \widetilde{f}_S(y) \, \widetilde{f}_S(\tau_i(y)),$$
  where $\tau_i(p)$ imposes the exact same bit restrictions with block $i$ and block $i + 1$ interchanged, and the cross term uses the prefix-restricted tensors $T^{(i)}_1$ (restricted to $p$'s bits in block $i$) and $T^{(i)}_2$ (restricted to $p$'s bits in block $i + 1$). Each evaluation takes $O(k n w^3 + k w^5)$ ops on $O(L)$-bit integers (and is itself a $\mathsf{GapL}$ function).

### 5.2 Proof of Theorem 3 (Lexicographically First Witness Search)

*Proof of Theorem 3.* For `FULLY-INDEPENDENT`, first test $\Delta_{\mathrm{ind}}(\varepsilon) = 0$. If positive, maintain a prefix $p$ (initially empty) satisfying $\Delta_{\mathrm{ind}}(p) > 0$. For $t = 1, \dots, N$, since $\Delta_{\mathrm{ind}}(p) = \Delta_{\mathrm{ind}}(p0) + \Delta_{\mathrm{ind}}(p1)$ with both summands nonnegative, at least one is strictly positive: set $p \leftarrow p0$ if $\Delta_{\mathrm{ind}}(p0) > 0$, else $p \leftarrow p1$ (which must satisfy $\Delta_{\mathrm{ind}}(p1) > 0$). By induction on $t$, $p$ is the lexicographically smallest length-$t$ prefix admitting an extension $y$ with $F(y) \neq G(y)$. At $t = N$, $p = y^*$ is the lexicographically smallest witness, found in $N = kn$ queries ($O(k^2 n^2 w^3)$ integer ops on $O(n L)$-bit integers, and in $\mathsf{FP}^{\mathsf{C_=L}}$ since each test $\Delta_{\mathrm{ind}}(p0) \stackrel{?}{=} 0$ is a $\mathsf{C_=L}$ query).

For `EXCHANGEABLE`, first compute $\Delta_1, \dots, \Delta_{n-1}$ in $O(n k w^5)$ ops. If all vanish, accept. Otherwise let $i \in \{1, \dots, n - 1\}$ be minimal with $\Delta_i > 0$, and perform the exact same $N$-step binary prefix search using $\Delta_i(p0) > 0$ (as $\Delta_i(p) = \Delta_i(p0) + \Delta_i(p1)$ with nonnegative terms). This returns the least failing swap $i$ and lexicographically smallest string $y^*$ with $\Pr[S(U) = y^*] \neq \Pr[S(U) = \tau_i(y^*)]$ in $O(k^2 n^2 w^3 + k^2 n w^5)$ integer ops on $O(L)$-bit integers (and in $\mathsf{FP}^{\mathsf{C_=L}}$). $\square$

### 5.3 Remarks on Layered WFA Equivalence and Cyclic Silent Transitions

**Remark 5.1 (Layered WFA Equivalence Viewpoint).** Both problems also admit direct reductions to equivalence of layered $\mathbb{Q}$-weighted finite automata (Schützenberger 1961; Tzeng 1992, 1996; Kiefer–Murawski–Ouaknine–Wachter–Worrell 2013):
- For `FULLY-INDEPENDENT`, the product of marginals $\prod_{i=1}^n \Pr[S(U)_i = y_i]$ is computed by a single **width-$w$** series automaton $S^{\mathrm{ind}}$ whose block-$i$ matrices are $\widetilde{M}_t(\sigma)$ with boundary transitions $\mathbf{1}_{V_{ik}} \widetilde{\mu}_i$.
- For `EXCHANGEABLE`, for each $i \in \{1, \dots, n - 1\}$, the permuted distribution $\widetilde{f}_S(\tau_i(y))$ is computed by a **width-$O(w^3)$** layered WFA $S^{\tau_i}$: before block $i$ and after block $i + 1$ it runs $S$; at the start of block $i$ (from $u \in V_{(i-1)k}$), it nondeterministically guesses the midpoint $v \in V_{ik}$ and simulates block $i + 1$ starting from $s = v$ while storing $(u, v, s)$ (width $\le w^3$), ending block $i$ at $(u, v, z)$ with weight $\widetilde{M}^{(i+1)}(y_i)_{v, z}$; across block $i + 1$ it simulates block $i$ starting from $r = u$ while storing $(r, v, z)$ (width $\le w^3$) and projects to $z$ on $r = v$, multiplying by $\widetilde{M}^{(i)}(y_{i+1})_{u, v}$. (When $k = 1$, exchangeability also reduces to a single equivalence check against a width-$(n + 1)$ Hamming-weight automaton storing the running Hamming weight $h \in \{0, \dots, n\}$ and dividing the final total weight at weight $h$ by $\binom{n}{h}$.)
Our direct $L_2$-collision method is strictly stronger on both axes: it establishes exact $\mathsf{C_=L}$-completeness directly (without calling Gaussian elimination) and improves the sequential polynomial bound for exchangeability from $O(n^2 k w^{12})$ (Bareiss elimination on width-$w^3$ WFAs) to $O(n k w^5)$.

**Remark 5.2 (Cyclic Almost-Surely Terminating Silent Transitions).** If a one-way logspace Turing machine is permitted arbitrary *cycles* of silent coin-flipping transitions between emitting consecutive output bits (e.g., exact rejection sampling for non-dyadic biases, halting with probability $1$ between output bits), the transition probabilities between emitting layers are given by the fundamental matrix $(I - Q)^{-1} R$ of the finite absorbing Markov chain on silent states. By Cramer's rule, every entry of $(I - Q)^{-1} R$ is a ratio of two $\mathsf{GapL}$ determinants with common nonzero denominator $\det(I - Q) \in \mathsf{GapL}$, so clearing $\det(I - Q)$ places exact decision of full independence and exchangeability in $\mathsf{DET} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$ (and even in $\mathsf{C_=L}$, since $\mathsf{GapL}$ is closed under $\det$ and products).

---

## 6. Complete Landscape of Watson's Fact 2.3 on Logspace Samplers (Theorem 4)

**Lemma 6.1 (Closure of $\mathsf{C_=L}$ Under Polynomial Conjunction and Polynomial Disjunction).**
If $\mathcal{L}_1, \dots, \mathcal{L}_m \in \mathsf{C_=L}$ are uniformly witnessed by $\mathsf{GapL}$ functions $g_j = f_j^+ - f_j^-$ ($j = 1, \dots, m = \mathrm{poly}(|x|)$), then:
1. $\bigcap_{j=1}^m \mathcal{L}_j \in \mathsf{C_=L}$ via $G_{\wedge} := \sum_{j=1}^m g_j^2 = \sum_{j=1}^m ((f_j^+)^2 + (f_j^-)^2) - 2 \sum_{j=1}^m f_j^+ f_j^- \in \mathsf{GapL}$ (zero iff $g_j = 0$ for all $j$).
2. $\bigcup_{j=1}^m \mathcal{L}_j \in \mathsf{C_=L}$ via $G_{\vee} := \prod_{j=1}^m g_j \in \mathsf{GapL}$ (computed by running $j = 1, \dots, m$ in series, nondeterministically choosing $+$ to run $f_j^+$ or $-$ to run $f_j^-$ while tracking the parity of chosen $-$ signs in $1$ bit of workspace; the difference between even-parity and odd-parity accepting paths equals $\prod_{j=1}^m (f_j^+ - f_j^-)$, which is zero iff $g_j = 0$ for some $j$).

*Proof of Theorem 4.*
**Part (1) (Membership of all $15$ Fact 2.3 languages in $\mathsf{C_=L}$):**
- `UNIFORM`: $\sum_y (2^N \widetilde{f}_S(y) - D)^2 = 2^N (2^N \sum_y \widetilde{f}_S(y)^2 - D^2) \in \mathsf{GapL}$ (using $N$ binary choices for $2^N$ and `BranchLayerDenom` for $D$).
- `IDENTICALLY-DISTRIBUTED`: for any pair $i, j \in \{1, \dots, n\}$, $\sum_{x \in \{0, 1\}^k} (R_j Q_j \widetilde{g}_i(x) - R_i Q_i \widetilde{g}_j(x))^2 \in \mathsf{GapL}$ via the same synchronized two-walk machinery; take the polynomial conjunction over $1 \le i < j \le n$ (Lemma 6.1(1)).
- `IID`: conjunction of `FULLY-INDEPENDENT` and `IDENTICALLY-DISTRIBUTED`.
- `K-WISE-UNIFORM`, `K-WISE-INDEPENDENT`, `K-WISE-EXCHANGEABLE` (constant $K \ge 2$): for every subset $I = \{i_1 < \dots < i_{K'}\} \subseteq \{1, \dots, n\}$ of size $K' = \min(K, n)$ (at most $\binom{n}{K} \le n^K$ subsets), treating all layers outside blocks $I$ as silent layers reduces the marginal distribution $S(U)_I$ to a silent-layer logspace $(k, K')$-sampler, whose uniformity / independence / exchangeability lies in $\mathsf{C_=L}$ by Remark 3.4; take the polynomial conjunction over $I$ (Lemma 6.1(1)).
- `2-WISE-UNCORRELATED`: interpreting $y_i \in \{0, 1\}^k$ as $\sum_{r=1}^k 2^{k - r} y_{i, r}$, linearity of expectation gives
  $$D \cdot \mathbb{E}[D_i] = \sum_{r=1}^k 2^{k - r} \cdot D \Pr[y_{i, r} = 1] \in \#\mathsf{L}, \qquad D \cdot \mathbb{E}[D_i D_j] = \sum_{r=1}^k \sum_{s=1}^k 2^{2k - r - s} \cdot D \Pr[y_{i, r} = 1 \wedge y_{j, s} = 1] \in \#\mathsf{L}$$
  (an $\mathsf{NL}$ machine guesses $r, s \in \{1, \dots, k\}$, performs $k - r$ resp. $2k - r - s$ consecutive $2$-way nondeterministic choices in $O(\log k)$ space to multiply by $2^{k - r}$ resp. $2^{2k - r - s}$, and runs a single unconstrained walk through $S$ verifying bit $1$ at positions $(i - 1)k + r$ and $(j - 1)k + s$). Hence $D^2 (\mathbb{E}[D_i D_j] - \mathbb{E}[D_i]\mathbb{E}[D_j]) \in \mathsf{GapL}$, and the polynomial conjunction over $1 \le i < j \le n$ lies in $\mathsf{C_=L}$.
- `K-EXISTS-UNIFORM`, `K-EXISTS-INDEPENDENT`, `K-EXISTS-IDENTICALLY-DISTRIBUTED`, `K-EXISTS-EXCHANGEABLE`, `2-EXISTS-UNCORRELATED`, and `NON-DISCORDANT` (exists a pair that is uncorrelated or identically distributed): polynomial disjunctions (Lemma 6.1(2)) of the above $\mathsf{C_=L}$ predicates over all $\binom{n}{K'}$ subsets (for constant $K \ge 2$).

**Part (2) (Strict Moore/Mealy hardness of the $9$ universal languages):**
- For `UNIFORM`, `IID`, `FULLY-INDEPENDENT`, `EXCHANGEABLE`, `K-WISE-UNIFORM`, `K-WISE-INDEPENDENT`, `2-WISE-UNCORRELATED`, and `K-WISE-EXCHANGEABLE` ($K \ge 3$): start from the $k = 1$ construction $S_{\mathrm{both}}$ of Proposition 4.3 (padding with extra independent uniform coordinates if $M + 2 < K$), and when $k > 1$ prepend $k - 1$ independent uniform bits to each coordinate (keeping the underlying state unchanged across those $k - 1$ layers, using probabilities in $\{1/4, 1/2, 1\}$). Then $x \in \mathcal{L} \implies S_{\mathrm{both}}(U)$ is uniform over $(\{0, 1\}^k)^n$, while $x \notin \mathcal{L} \implies$ writing $D_{M+1} = I + r$ and $D_{M+2} = J + (r \oplus b)$ with independent uniform even $I, J \in \{0, 2, \dots, 2^k - 2\}$ gives $\mathrm{Cov}(D_{M+1}, D_{M+2}) = \mathrm{Cov}(r, r \oplus b) = (1 - 2p)/4 \neq 0$ (as in Watson's Corollary 3.3), and $(D_M, D_{M+1}, D_{M+2})$ fails exchangeability.
- For `IDENTICALLY-DISTRIBUTED` and `2-WISE-EXCHANGEABLE`: build $S_{\mathrm{exch}}$ on $n = M + 1$ coordinates outputting $D_1, \dots, D_M \sim \mathrm{Unif}(\{0, 1\}^k)$ i.i.d. (independent of $G$) and $D_{M+1}$ equal to $(k - 1)$ independent uniform bits followed by $b = \mathbf{1}[v_M \in A]$. Then $x \in \mathcal{L} \implies S_{\mathrm{exch}}(U)$ is uniform, while $x \notin \mathcal{L} \implies \Pr[\mathrm{LSB}(D_1) = 1] = 1/2 \neq p = \Pr[\mathrm{LSB}(D_{M+1}) = 1]$, so $(D_1, D_{M+1})$ is neither identically distributed nor $2$-wise exchangeable.

**Part (3) (Silent-layer `PANOPTIC-STATS` hardness):**
Given $(G, A)$ from Lemma 4.1(2) with $p = \Pr[G \text{ reaches } A]$ and any $k \ge 1, n \ge 2$, construct the silent-layer logspace $(k, n)$-sampler $T_G$:
1. Execute $G$ silently ($M$ silent layers), then collapse layer $M$ silently to $(b, \mathsf{wait})$ where $b := \mathbf{1}[v_M \in A]$ and state space $\{0, 1\} \times \{\mathsf{wait}, \mathsf{emit}, \mathsf{done}\}$ (width $6$).
2. For each coordinate $i = 1, \dots, n$: first emit $k - 1$ independent uniform bits (keeping state $(b, q)$ unchanged), then emit the least significant bit via the width-$6$ Moore/Mealy automaton:
   - $(b, \mathsf{wait}) \xrightarrow{1,\, 1/2} (b, \mathsf{wait})$ and $(b, \mathsf{wait}) \xrightarrow{0,\, 1/2} (b, \mathsf{emit})$;
   - $(b, \mathsf{emit}) \xrightarrow{b,\, 1} (b, \mathsf{done})$;
   - $(b, \mathsf{done}) \xrightarrow{0,\, 1/2} (b, \mathsf{done})$ and $(b, \mathsf{done}) \xrightarrow{1,\, 1/2} (b, \mathsf{done})$.

This realizes **verbatim** the sampling algorithm of Watson's Lemma 3.1 + Corollary 3.3 (`v011a001.pdf`, pp. 8–10) with width $\max(\mathrm{width}(G), 6)$ and probabilities strictly in $\{1/2, 1\}$. Therefore $p = 1/2 \implies T_G(U)$ is uniform, and $p \neq 1/2 \implies T_G(U)$ is discordant (every pair of coordinates is neither uncorrelated nor identically distributed). Hence `PANOPTIC-STATS` is $\mathsf{prC_=L}$-hard, and all $15$ languages in Fact 2.3 are $\mathsf{C_=L}$-complete for silent-layer logspace samplers. $\square$

---

## 7. Mechanical Verification and Scope / Open Boundaries

### 7.1 Mechanical Verification (`verify.py`)

The standalone zero-float, zero-division verifier [`verify.py`](verify.py) (verified AST `FLOATS: []`, `DIVS: []`, executed under `.venv/bin/python -B -W error -u`) mechanically checks:
1. Exact agreement between the integer $L_2$-collision algorithms (Theorems 1–3), the **literal $\#\mathsf{L}$ DAG path-counting graphs** (`BranchInt`, `BranchWeight`, `BranchLayerDenom`, `BranchR`, $M_A^{\mathrm{ind}}, M_B^{\mathrm{ind}}, M_A^{\mathrm{exch}}, M_B^{\mathrm{exch}}$), the width-$O(w^3)$ adjacent-swap WFA Bareiss equivalence check (Remark 5.1), and exact $2^{kn}$/$n!$ brute-force ground truth across canonical adversarial samplers (3-bit XOR parity, Hamming-weight-2 Pólya urn, non-dyadic independent biases, $k = 2$ non-independent exchangeable urn, $\mathbb{Z}_3$-cyclic non-exchangeable sampler, hidden-state IID illusion, edge cases $n = 1$, zero-weight edges, Moore conversion, unreachable states, silent layers).
2. End-to-end verification of the $\mathsf{C_=L}$-hardness reductions: Lemma 4.1 normal-form DAGs (with unequal halting depths $t_0 \in \{1, 2\}$), $S_{\mathrm{ind}}$ (out-degree $\le 2$, weights $\{1/2, 1\}$), $S_{\mathrm{both}}$ ($k = 1, 2$, confirming identically distributed marginals on NO instances), and the width-$6$ silent-layer `PANOPTIC-STATS` sampler $T_G$ (confirming uniform on YES and discordant on NO).
3. Randomized exact fuzzing across $220$ seeded samplers ($k \in \{1, 2, 3\}$, $n \in \{1, 2, 3, 4\}$, non-dyadic unreduced rational weights) with $100\%$ exact match on decisions and lexicographically smallest witnesses.
4. Large-scale stress test at $k = 4, n = 12$ ($2^{48} \approx 2.81 \times 10^{14}$ outcomes) confirming exact polynomial-time decision and 48-bit witness extraction with direct forward-pass refutation verification.

### 7.2 What Is Not Established

Other open problems listed in Watson (2015) Section 7 remain outside the scope of this settlement:
- Deciding statistical properties for **two-way** randomness logspace samplers (which have unbounded reuse of random bits), **depth-2 circuit** samplers, or **$d$-local samplers** with $d \ge 3$ or $k \ge 2$.
- **Approximate** (close-versus-far in total variation distance) full independence and exchangeability for logspace samplers (note that deciding TV distance between hidden Markov models / logspace samplers is closely related to min-entropy estimation and has different complexity behavior; cf. Lyngsø–Pedersen 2002, Chen–Kiefer 2014).
- Deciding whether a general circuit sampler outputs a **mixture of i.i.d. distributions** (finite De Finetti mixture vs. exchangeability).
- Tightness of out-degree $\le 2$ (probabilities strictly in $\{1/2, 1\}$) for `EXCHANGEABLE` in the strict $k = 1$ no-silent-layer model (our Proposition 4.3 proves $\mathsf{C_=L}$-hardness using probabilities in $\{1/4, 1/2, 1\}$ for $k = 1$ and strictly $\{1/2, 1\}$ with out-degree $\le 2$ for every $k \ge 2$).

---

## References

- E. Allender and M. Ogihara, *Relationships among $\mathsf{PL}$, $\#\mathsf{L}$, and the determinant*, RAIRO Theoretical Informatics and Applications **30**(1):1–21, 1996.
- C. Álvarez and B. Jenner, *A very hard log-space counting class*, Theoretical Computer Science **107**(1):3–30, 1993.
- J. Kamp, A. Rao, S. P. Vadhan, and D. Zuckerman, *Deterministic extractors for small-space sources*, J. Comput. System Sci. **77**(1):191–220, 2011.
- S. Kiefer, A. S. Murawski, J. Ouaknine, B. Wachter, and J. Worrell, *On the complexity of equivalence and minimisation for $\mathbb{Q}$-weighted automata*, Logical Methods in Computer Science **9**(1:8):1–22, 2013.
- M.-P. Schützenberger, *On the definition of a family of automata*, Information and Control **4**(2–3):245–270, 1961.
- L. Trevisan, S. P. Vadhan, and D. Zuckerman, *Compression of samplable sources*, Computational Complexity **14**(3):186–227, 2005.
- W.-G. Tzeng, *A polynomial-time algorithm for the equivalence of probabilistic automata*, SIAM J. Comput. **21**(2):216–227, 1992; *On path equivalence of nondeterministic finite automata*, Information Processing Letters **58**(1):43–46, 1996.
- T. Watson, *The complexity of deciding statistical properties of samplable distributions*, ECCC TR13-124 (2013) / *STACS 2014*, pp. 663–674 / *Theory of Computing* **11**(1):1–34, 2015, `DOI:10.4086/toc.2015.v011a001`.
- T. Watson, *The complexity of estimating min-entropy*, ECCC TR12-070 (2012/2014) / *Computational Complexity* **25**(1):153–175, 2016, `DOI:10.1007/s00037-014-0091-2`.
