# Exponential Lower Bounds for Set-Multilinear Circuits with Few Proof-Tree Types and Sums of ROABPs Computing the Permanent and Determinant

**Label:** Written proof, internally audited (mechanically verified on small/exact cases in `verify.py` and independent `notes/check-69-verify.py`, pure stdlib, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`; blind Pro adversarial audit PASS by `audit-107`; Gate 3 novelty check PASS; not externally peer-reviewed).

---

## 1. Exact Problem Statement and Verbatim Primary Source

From V. Arvind and S. Raja, *"Some Lower Bound Results for Set-Multilinear Arithmetic Computations"*, `arXiv:1511.02308v1` (`sm-journal_nov6.tex`, published in *Chicago J. Theor. Comput. Sci.* 2016, Article 6), **Section 6 (*Summary and open problems*, lines 1528–1531)**:

> Some interesting open questions arise from our work: can we show lower bounds for $f(n)$-narrow set-multilinear ABPs for $f(n)=O(n)$? Another question is proving lower bounds for set-multilinear circuits with polynomially (or even $O(n)$) many proof trees computing $\mathrm{PER}_n$.

### Exact Definitions and Model Alignment (`arXiv:1511.02308v1`)

Let $\mathbb{F}$ be an arbitrary field, and let $X = X_1 \sqcup X_2 \sqcup \dots \sqcup X_d$ be a partition of the variable set $X$. For the $n \times n$ permanent $\mathrm{PER}_n(X) = \sum_{\pi \in S_n} \prod_{i=1}^n x_{i,\pi(i)}$ and determinant $\mathrm{DET}_n(X) = \sum_{\pi \in S_n} \operatorname{sgn}(\pi)\prod_{i=1}^n x_{i,\pi(i)}$, we have $d = n$ and the row-wise partition $X_i = \{x_{i,1}, \dots, x_{i,n}\}$ for $i \in [n]$ (§1, L128–132).

1. **Set-multilinear arithmetic circuits (§1, L141–153):** A directed acyclic graph (DAG) $C$ whose leaves are labeled by elements of $X \cup \mathbb{F}$ and whose internal gates are $+$ gates (allowed arbitrary fanin and $\mathbb{F}$-weighted incoming wires, generalizing the fanin-2 model) and fanin-2 $\times$ gates, such that each gate $v$ carries an index set $I_v \subseteq [d]$ with $I_u = I_v$ for every input $u$ of a $+$ gate $v$, $I_v = I_{v_1} \sqcup I_{v_2}$ for a $\times$ gate $v$ with inputs $v_1, v_2$, and $I_{\mathrm{out}} = [d]$ at the output gate. The *size* $s$ of $C$ is the number of gates in $C$.
2. **Proof trees and proof-tree types (§5, L1107–1160 & §5.1, L1334–1346, Theorem 32 `\label{thm:sm-pt-decom}` L1488–1495, Corollary 33 L1511–1516):** A *proof tree* of $C$ is a multiplicative subcircuit obtained top-down from the output gate by keeping one incoming wire at each $+$ gate and both incoming wires at each $\times$ gate. Dropping variable and gate names (and ignoring constant leaves, L1122) produces a *proof tree type*: a rooted full binary tree $T$ with $d$ leaves where the root is labeled $[d]$, the leaves are labeled $\{1\}, \dots, \{d\}$, and every internal node $u$ with children $u_1, u_2$ satisfies $I_u = I_{u_1} \sqcup I_{u_2}$ (Definition 24, L1128–1140). As specified in §5.1 (L1334–1346) and Theorem 32 / Corollary 33 (L1488–1516), Section 6's second question concerns the total number $t$ of distinct *proof tree types* occurring in $C$ (note that if a circuit had at most $\operatorname{poly}(n)$ proof trees in total rather than proof tree types, it could compute at most $\operatorname{poly}(n) < n!$ monomials and could never compute $\mathrm{PER}_n$). Arvind–Raja proved $s = \Omega(2^{n^{1/4}/\log n})$ only for $t \le n^{1/2-\varepsilon}$ (Corollary 33, L1511–1516).
3. **Set-multilinear ABPs, ordered smABPs (ROABPs), and $w(d)$-narrow smABPs (§1 L155–177, §3 L445–471 & Definition 8 L547–551):** A set-multilinear ABP (smABP) is a layered DAG with layers $0, 1, \dots, d$, source $s_0$ at layer $0$, sink $t_0$ at layer $d$, and each layer-$k$ node $v$ labeled by a type $I_v \in \binom{[d]}{k}$, where every edge $(u, v)$ is labeled by a homogeneous linear form in $X_i$ with $I_v = I_u \sqcup \{i\}$. The *type width* at layer $k$ is $|\{I_v : v \in V_k\}|$. An smABP of type width $1$ at every layer is an *ordered* smABP (equivalently, a row-wise ROABP in some ordering $\sigma \in S_d$; Proposition 6, L458–464). An smABP is *$w(d)$-narrow* if its type width at layer $d - w(d)$ is $O(w(d))$ (Definition 8, L547–551). Arvind–Raja proved $2^{n^{\Omega(1)}}$ size lower bounds for $\mathrm{PER}_n$ and $\mathrm{DET}_n$ against $n^{1/2-\varepsilon}$-narrow smABPs (Theorem 9 `\label{lb-smabp}` L553–558, Remark 11 L682–686) and sums of $t \le n^{1/2-\varepsilon}$ ROABPs (Corollary 12 `\label{cor:lb-smabp}` L692–698).

---

## 2. Summary of Main Results and Honest Scope

We completely and unconditionally resolve **Open Question 2** of Arvind–Raja (`arXiv:1511.02308v1`, §6, L1529–1531) with **exponential** lower bounds over **every** field $\mathbb{F}$ (including $\operatorname{char}(\mathbb{F}) = 2$), for **both** $\mathrm{PER}_n$ and $\mathrm{DET}_n$, extending well beyond $\operatorname{poly}(n)$ proof-tree types all the way to sub-exponentially many ($2^{n^\alpha}$, any $\alpha < 1$) proof-tree types. As direct consequences of the same partition-independent full-rank projection, we also establish an unconditional $2^{\Omega(n^{1/3})}$ total-width lower bound against **unrestricted** sums of ROABPs ($\sum\mathsf{ROABP}$) computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$, an exponential lower bound for middle-layer $n^{1/2-\varepsilon}$-type-width smABPs computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$, and a sharp barrier showing why Open Question 1 ($O(n)$-narrow smABPs) lies beyond all single-word relative-rank methods.

- **Theorem 1 (Resolution of Open Question 2 — Few-Proof-Tree-Type Circuits for $\mathrm{PER}_n$ and $\mathrm{DET}_n$):** Let $\mathbb{F}$ be any field (arbitrary characteristic), let $n \ge 4$, and put $d := 2\lfloor n/4 \rfloor$. Let $C$ be any set-multilinear circuit of size $s$ over $\mathbb{F}$ computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$ with at most $t \ge 1$ distinct proof-tree types. For every integer $r$ satisfying
  $$256 \le r \le \frac{d}{2} \qquad \text{and} \qquad \frac{d}{r} > 20 \log_2\!\big(t \sqrt{2d}\big),$$
  we have
  $$s > \frac{1}{2}\cdot 2^{\sqrt{r}/512}.$$
  In particular:
  - **Corollary 1a ($O(n)$ and $\operatorname{poly}(n)$ proof-tree types — verbatim Open Question 2):** For any constants $C_0 \ge 1$ and $c \ge 0$, if $t \le C_0 n^c$, then for all sufficiently large $n$,
    $$s \ge 2^{\Omega\!\left(\sqrt{\frac{n}{(c+1)\log n}}\right)}.$$
  - **Corollary 1b (Sub-exponential proof-tree types):** For any constant $\alpha \in (0, 1)$, if $t \le 2^{n^\alpha}$, then for all sufficiently large $n$,
    $$s \ge 2^{\Omega\!\left(n^{(1-\alpha)/2}\right)}.$$
  - **Corollary 1c (Unrestricted $\sum\mathsf{ROABP}$ / $\sum\mathsf{smABP}$ for $\mathrm{PER}_n$ and $\mathrm{DET}_n$):** Let $\mathbb{F}$ be any field and suppose $\mathrm{PER}_n = \sum_{i=1}^t A_i$ (or $\mathrm{DET}_n = \sum_{i=1}^t A_i$), where each $A_i$ is an ordered set-multilinear ABP (row-wise ROABP in an arbitrary row ordering $\sigma_i \in S_n$) of width $w_i$, max-width $w = \max_i w_i$, and total width $W = \sum_{i=1}^t w_i$. Then for every integer $q \ge 1$ satisfying $r := \lfloor d/q \rfloor \ge 64$ and $q > 5\log_2(t\sqrt{2d})$, we have $w > \frac{1}{2}\cdot 2^{\sqrt{r}/32}$. Consequently, without any bound on $t$, for all sufficiently large $n$,
    $$W \ge 2^{\Omega(n^{1/3})}$$
    (and for $t \le C_0 n^c$, $w \ge 2^{\Omega(\sqrt{n/((c+1)\log n)})}$).

- **Theorem 2 (Balanced-Layer $n^{1/2-\varepsilon}$-Type-Width smABP Lower Bound for $\mathrm{PER}_n$ and $\mathrm{DET}_n$):** Let $\mathbb{F}$ be any field, $n \ge 16$, $d := 2\lfloor n/4 \rfloor$, and let $P$ be any set-multilinear ABP over $\mathbb{F}$ computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$. Suppose layer $k \in \{1, \dots, n-1\}$ has $m := \min(k, n-k) \ge 7$ and type width $t \ge 1$. Put $m' := \lceil (m - 3)/4 \rceil$. Whenever $4 t \sqrt{d} < 2^{(m-3)/6}$ and $t < \frac{\sqrt{m'}}{2}$, the width $W_k = |V_k|$ at layer $k$ satisfies
  $$W_k > \frac{1}{2}\cdot 2^{\frac{\sqrt{m'}}{2t}}.$$
  In particular, at any balanced layer $k \in [\alpha n, (1-\alpha)n]$ (e.g., the middle layer $k = \lfloor n/2 \rfloor$), type width $t \le n^{1/2-\varepsilon}$ forces layer-$k$ width $W_k \ge 2^{\Omega(\sqrt{\alpha}\, n^\varepsilon)}$. This generalizes Arvind–Raja Theorem 9 / Remark 11 from boundary layers $n - n^{1/2-\varepsilon}$ (where $|\bigcup_v \overline{I_v}| \ll n$) to balanced layers (where $|\bigcup_v \overline{I_v}| = n$ already at $t = 2$).

- **Proposition 3 (Single-Word Relative-Rank Barrier for Open Question 1 — $O(n)$-Narrow smABPs):** For every integer $d \ge 4$, every $k \in \{1, \dots, d-1\}$, and the $d$ cyclic intervals $I_j = \{j, j+1, \dots, j+k-1\} \bmod d$ ($j \in [d]$, giving type width $\le d = O(f(d))$ whenever $f(d) = \Theta(d)$), every real weight vector $w \in [-L, +L]^d$ (balanced or unbalanced) satisfies
  $$\min_{j \in [d]} \Big(|w_{I_j}| + |w_{\overline{I_j}}| - |w_{[d]}|\Big) \le 2L.$$
  Hence no single-word relative-rank measure $\mathrm{rk}_w$ applied at layer $k$ can prove a lower bound exceeding $2^L = \max_i |X_i|$ on multi-partition rank across $O(d)$ cuts. Moreover, for even $m = d/2$ and $k = m$, there is an explicit polynomial $H$ over $\mathbb{F}(Y, Y', z)[X_1, \dots, X_d]$ ($|X_i| = 2$) of multi-partition rank $\le d/2$ across the $d/2$ cyclic intervals whose partial-derivative matrix $\mathcal{M}_w(H)$ has exact full rank $2^{d/2}$ ($\mathrm{rk}_w(H) = 1$) for **every** balanced word $w \in \{-1, +1\}^d$.

### Novelty & Relationship to Prior Art

- **Versus Arvind–Raja (`arXiv:1511.02308v1` / `ECCC TR15-176` / *CJTCS* 2016):** In `arXiv:1511.02308v1` (Corollary 12 & Corollary 33), Arvind–Raja proved $2^{n^{\Omega(1)}}$ lower bounds for sums of $t \le n^{1/2-\varepsilon}$ ROABPs and set-multilinear circuits with $t \le n^{1/2-\varepsilon}$ proof-tree types computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$. In the companion `ECCC TR15-176` / *CJTCS* 2016 version (as cited in `CKSS24` §1.2), the sum-of-$t$-ROABPs bound for $\mathrm{PER}_n$ was stated as $2^{\Omega(n/t)}$, which remains vacuous once $t = \Omega(n)$ (and cannot handle $t = O(n)$ or $t = \operatorname{poly}(n)$ proof-tree types). Our Theorem 1 and Corollaries 1a–1c overcome this linear threshold unconditionally, proving $s \ge 2^{\Omega(\sqrt{n/((c+1)\log n)})}$ for $t \le C_0 n^c$ proof-tree types (and $2^{\Omega(n^{(1-\alpha)/2})}$ up to $t \le 2^{n^\alpha}$) as well as $W \ge 2^{\Omega(n^{1/3})}$ total width for **unrestricted** $\sum\mathsf{ROABP}$ (arbitrary $t$) computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$.
- **Versus Chatterjee–Kush–Saraf–Shpilka (`arXiv:2312.15874v3`, CCC 2024 / *SIAM J. Comput.*):** `CKSS24` introduced multi-block slicing of ordered smABPs to prove exponential $\sum\mathsf{smABP}$ lower bounds for their explicit full-rank polynomials $NW_{n,n}, F_{n,n}, G_{n,n}$, but did **not** obtain lower bounds for $\mathrm{PER}_n$ or $\mathrm{DET}_n$ (nor for few-proof-tree-type circuits). Naive degree-$m$ row restrictions of $\mathrm{PER}_n$ hit a structural rank ceiling $\binom{n}{n/2} \le 2^n$, trapping $m \le 4$ where $4$-regular Hall-balanced split counts decay exponentially. Our **Lemma 1** bypasses this barrier completely via the partition-independent block-$Z$ / indeterminate-$Y$ projection $M(Z, Y)$ over $\mathbb{F}(Y)$ (working in every characteristic, including $\operatorname{char}(\mathbb{F}) = 2$, and for both $\mathrm{PER}_n$ and $\mathrm{DET}_n$), while our **Lemma 3** introduces a direct **LCA-closure tree-cluster DAG factorization** that avoids the $O(\log n)$ formula-depth blowup of Arvind–Raja Lemma 29 (`lem:uni_pt_dr`) and improves the proof-tree-type bound from $2^{\Omega(\sqrt{n}/(\log n)^{3/2})}$ to $2^{\Omega(\sqrt{n/\log n})}$.
- **Versus `openai/math` `#379` (Nov 2026):** `#379` proves quasipolynomial $\exp(c(\log n)^2/(\log\log n)^2)$ lower bounds for general circuits computing $\mathrm{PER}_n$ outside characteristic $2$. Our Theorem 1 and Corollaries 1a–1c yield **exponential** $2^{n^{\Omega(1)}}$ lower bounds ($2^{\Omega(\sqrt{n/\log n})}$ for $\operatorname{poly}(n)$ proof-tree types and $2^{\Omega(n^{1/3})}$ for unrestricted $\sum\mathsf{ROABP}$), hold over **every** field (including $\operatorname{char}(\mathbb{F}) = 2$), and cover **both** $\mathrm{PER}_n$ and $\mathrm{DET}_n$.
- **Honest Non-Claim (What Remains Open):** Open Question 1 of Arvind–Raja §6 (L1528–1529) — superpolynomial or exponential lower bounds for $f(n)$-narrow set-multilinear ABPs with $f(n) = O(n)$ (type width $O(n)$ at a single layer $n - f(n)$) — remains open; Proposition 3 (together with the fact that CKSS24's $G_{n,n} \in \mathsf{VBP}$ has a $\operatorname{poly}(n)$-size $(n/2)$-narrow smABP with type width $\le n$ at every layer) shows that resolving Open Question 1 requires going beyond single-word relative-rank and arc-full-rank measures. General set-multilinear circuits/ABPs for $\mathrm{PER}_n$ or $\mathrm{DET}_n$ with unrestricted proof-tree types also remain open.

---

## 3. Preliminaries: Relative Rank and Elementary Probability Bounds

Let $\mathbb{K}$ be any field and let $Z = Z_1 \sqcup \dots \sqcup Z_d$ be a partition of $2d$ variables into $d$ sets of size $|Z_a| = 2$, say $Z_a = \{z_{a,1}, z_{a,2}\}$. For any subset $S \subseteq [d]$, let $\mathbb{K}_{\mathrm{sm}}[Z_S]$ denote the space of set-multilinear polynomials over $\bigsqcup_{a \in S} Z_a$, with $\mathbb{K}_{\mathrm{sm}}[Z_\emptyset] := \mathbb{K}$.

For any word $w = (w_1, \dots, w_d) \in \{-1, +1\}^d$ and $S \subseteq [d]$, write $w_S := \sum_{a \in S} w_a$, $\mathcal{P}_w(S) := \{a \in S : w_a = +1\}$, and $\mathcal{N}_w(S) := \{a \in S : w_a = -1\}$. For $g \in \mathbb{K}_{\mathrm{sm}}[Z_S]$, let $\mathcal{M}_{w|_S}(g)$ be the $2^{|\mathcal{P}_w(S)|} \times 2^{|\mathcal{N}_w(S)|}$ partial-derivative matrix whose rows are indexed by set-multilinear monomials $m_1$ over $Z_{\mathcal{P}_w(S)}$, whose columns are indexed by set-multilinear monomials $m_2$ over $Z_{\mathcal{N}_w(S)}$, and whose $(m_1, m_2)$-entry is the coefficient of $m_1 m_2$ in $g$. Define the *relative rank* (following Limaye–Srinivasan–Tavenas):
$$\mathrm{rk}_{w|_S}(g) := \frac{\operatorname{rank}_{\mathbb{K}}\!\big(\mathcal{M}_{w|_S}(g)\big)}{2^{|S|/2}} \in [0, 1].$$
For $S = \emptyset$ and $g \in \mathbb{K}$, $\mathcal{M}_{w|_\emptyset}(g)$ is the $1 \times 1$ matrix $(g)$, so $\mathrm{rk}_{w|_\emptyset}(g) \in \{0, 1\}$. When $S = [d]$, we write $\mathcal{M}_w(g)$ and $\mathrm{rk}_w(g)$; when $w_{[d]} = 0$ with $P = \mathcal{P}_w([d])$ and $N = \mathcal{N}_w([d])$, we also write $\mathcal{M}_{P|N}(g) := \mathcal{M}_w(g)$.

### Lemma 0 (Standard Properties of Relative Rank)
Let $w \in \{-1, +1\}^d$.
1. **(Imbalance)** For any $S \subseteq [d]$ and $g \in \mathbb{K}_{\mathrm{sm}}[Z_S]$, $\mathrm{rk}_{w|_S}(g) \le 2^{-|w_S|/2}$.
2. **(Sub-additivity)** For any $f, g \in \mathbb{K}_{\mathrm{sm}}[Z_S]$, $\mathrm{rk}_{w|_S}(f + g) \le \mathrm{rk}_{w|_S}(f) + \mathrm{rk}_{w|_S}(g)$.
3. **(Multiplicativity)** If $S_1 \sqcup \dots \sqcup S_q = [d]$ (allowing some $S_j = \emptyset$) and $g_j \in \mathbb{K}_{\mathrm{sm}}[Z_{S_j}]$, then
   $$\mathrm{rk}_w\!\left(\prod_{j=1}^q g_j\right) = \prod_{j=1}^q \mathrm{rk}_{w|_{S_j}}(g_j) \le \prod_{j=1}^q 2^{-|w_{S_j}|/2} = 2^{-\frac{1}{2}\sum_{j=1}^q |w_{S_j}|}.$$

*Proof.* (1) The matrix $\mathcal{M}_{w|_S}(g)$ has $2^{|\mathcal{P}_w(S)|}$ rows and $2^{|\mathcal{N}_w(S)|}$ columns, so its rank is at most $2^{\min(|\mathcal{P}_w(S)|, |\mathcal{N}_w(S)|)} = 2^{(|S| - |w_S|)/2}$; dividing by $2^{|S|/2}$ gives $2^{-|w_S|/2}$. (2) Follows from $\operatorname{rank}(A + B) \le \operatorname{rank}(A) + \operatorname{rank}(B)$. (3) Because $S_1, \dots, S_q$ are pairwise disjoint, ordering row and column monomials compatibly expresses $\mathcal{M}_w(\prod_{j=1}^q g_j)$ as the Kronecker product $\bigotimes_{j=1}^q \mathcal{M}_{w|_{S_j}}(g_j)$, whose rank over any field $\mathbb{K}$ equals $\prod_{j=1}^q \operatorname{rank}_{\mathbb{K}}(\mathcal{M}_{w|_{S_j}}(g_j))$; dividing by $2^{d/2} = \prod_{j=1}^q 2^{|S_j|/2}$ yields equality, and applying (1) to each factor gives the inequality. $\blacksquare$

### Lemma 4 (Self-Contained Elementary Combinatorial & Probabilistic Bounds)
1. **(Central binomial bounds)** For every integer $k \ge 1$,
   $$\frac{1}{\sqrt{4k}} \le \frac{\binom{2k}{k}}{4^k} \le \frac{1}{\sqrt{3k + 1}}.$$
   Consequently, for every integer $m \ge 1$, $\frac{\binom{m}{\lfloor m/2 \rfloor}}{2^m} \le \frac{1}{\sqrt{m+1}}$, and for every even integer $d \ge 2$, $\frac{\binom{d}{d/2}}{2^d} \ge \frac{1}{\sqrt{2d}}$.
2. **(Rademacher anti-concentration)** Let $S$ be a finite set of size $m \ge 64$, and let $w_a \in \{-1, +1\}$ ($a \in S$) be independent uniform random signs. Then
   $$\Pr\!\left[|w_S| \le \frac{\sqrt{m}}{8}\right] < \frac{1}{4}.$$
3. **(Exact one-line Chernoff bounds)**
   - If $I_1, \dots, I_b$ are independent $\{0, 1\}$-valued random variables with $\Pr[I_j = 1] \le \frac{1}{4}$ for every $j \in [b]$, then
     $$\Pr\!\left[\sum_{j=1}^b I_j \ge \frac{b}{2}\right] \le \left(\frac{3}{4}\right)^{b/2} < 2^{-b/5}.$$
   - If $Y \sim \mathrm{Bin}(K, \frac{1}{2})$ with $K \ge 1$, then
     $$\Pr\!\left[Y \le \frac{K}{4}\right] \le \left(\frac{2}{3^{3/4}}\right)^K < 2^{-K/6}.$$
4. **(Hypergeometric point-probability bound)** Let $d \ge 4$ be even, let $J \subseteq [d]$ satisfy $1 \le |J| \le d - 1$, and put $m := \min(|J|, d - |J|)$. If $P$ is drawn uniformly from $\binom{[d]}{d/2}$, then for every integer $a$,
   $$\Pr\big[|P \cap J| = a\big] < \frac{2}{\sqrt{m}}.$$

*Proof.*
(1) Both inequalities hold at $k = 1$ since $\binom{2}{1}/4 = 1/2$ and $\frac{1}{\sqrt{4}} = \frac{1}{\sqrt{3+1}} = \frac{1}{2}$. For the induction step $k \to k + 1$, squaring the ratio $\frac{\binom{2k+2}{k+1}/4^{k+1}}{\binom{2k}{k}/4^k} = \frac{2k+1}{2k+2}$ gives:
- Upper bound: $(2k+1)^2(3k+4) = 12k^3 + 28k^2 + 19k + 4 < 12k^3 + 28k^2 + 20k + 4 = (2k+2)^2(3k+1)$, so $\left(\frac{2k+1}{2k+2}\right)^2 < \frac{3k+1}{3k+4}$.
- Lower bound: $(2k+1)^2(k+1) = 4k^3 + 8k^2 + 5k + 1 > 4k^3 + 8k^2 + 4k = 4k(k+1)^2$, so $\left(\frac{2k+1}{2k+2}\right)^2 > \frac{k}{k+1}$.

For general $m \ge 1$: if $m = 2k$ ($k \ge 1$), $3k + 1 = \frac{3}{2}m + 1 > m + 1$; if $m = 2k + 1$ ($k \ge 0$), $\binom{2k+2}{k+1} = 2\binom{2k+1}{k}$, so $\frac{\binom{2k+1}{k}}{2^{2k+1}} = \frac{\binom{2k+2}{k+1}}{4^{k+1}} \le \frac{1}{\sqrt{3(k+1)+1}} = \frac{1}{\sqrt{\frac{3}{2}m + \frac{5}{2}}} < \frac{1}{\sqrt{m+1}}$. For even $d = 2k$, $\frac{1}{\sqrt{4k}} = \frac{1}{\sqrt{2d}}$.

(2) Since $w_S = 2|\{a \in S : w_a = +1\}| - m$, every attainable value $x$ of $w_S$ has $x \equiv m \pmod 2$ and satisfies $\Pr[w_S = x] \le \frac{\binom{m}{\lfloor m/2 \rfloor}}{2^m} \le \frac{1}{\sqrt{m+1}}$ by (1). The interval $[-\frac{\sqrt{m}}{8}, +\frac{\sqrt{m}}{8}]$ of length $\frac{\sqrt{m}}{4}$ contains at most $\lfloor \frac{\sqrt{m}}{8} \rfloor + 1$ integers congruent to $m \pmod 2$. Since $m \ge 64$, we have $1 \le \frac{\sqrt{m}}{8}$, so at most $\frac{\sqrt{m}}{4}$ values occur, yielding
$$\Pr\!\left[|w_S| \le \frac{\sqrt{m}}{8}\right] \le \frac{\sqrt{m}}{4} \cdot \frac{1}{\sqrt{m+1}} < \frac{1}{4}.$$

(3) For the first bound, apply Markov's inequality to $3^{\sum_{j=1}^b I_j}$: since $\mathbb{E}[3^{I_j}] = 1 + 2\Pr[I_j = 1] \le 1 + \frac{1}{2} = \frac{3}{2}$,
$$\Pr\!\left[\sum_{j=1}^b I_j \ge \frac{b}{2}\right] \le 3^{-b/2}\prod_{j=1}^b \mathbb{E}[3^{I_j}] \le 3^{-b/2}\left(\frac{3}{2}\right)^b = \left(\frac{3}{4}\right)^{b/2} < 2^{-b/5},$$
where the final strict inequality is $(4/3)^5 = 1024/243 > 4 = 2^2$ (i.e., $1024 > 972$).
For the second bound, apply Markov's inequality to $3^{-Y}$: since $\mathbb{E}[3^{-Y}] = \left(\frac{1 + 1/3}{2}\right)^K = (2/3)^K$,
$$\Pr\!\left[Y \le \frac{K}{4}\right] \le 3^{K/4}\left(\frac{2}{3}\right)^K = \left(\frac{2}{3^{3/4}}\right)^K < 2^{-K/6},$$
where the final strict inequality is $(2 \cdot 2^{1/6} / 3^{3/4})^{12} = 2^{14}/3^9 = 16384/19683 < 1$.

(4) Put $K := |J|$. Since $1 \le K \le d - 1$ and $\max(K, d - K) = d - m \ge d/2$, we have $(K + 1)(d - K + 1) = (m + 1)(d - m + 1) > m \cdot \frac{d}{2}$. Applying both halves of (1) to $\Pr[|P \cap J| = a] = \frac{\binom{K}{a}\binom{d-K}{d/2 - a}}{\binom{d}{d/2}}$ (which vanishes unless $0 \le a \le K$ and $0 \le d/2 - a \le d - K$) gives
$$\Pr\big[|P \cap J| = a\big] = \frac{\frac{\binom{K}{a}}{2^K}\cdot \frac{\binom{d-K}{d/2 - a}}{2^{d-K}}}{\frac{\binom{d}{d/2}}{2^d}} \le \frac{\frac{1}{\sqrt{K+1}}\cdot \frac{1}{\sqrt{d-K+1}}}{\frac{1}{\sqrt{2d}}} = \sqrt{\frac{2d}{(K+1)(d-K+1)}} < \sqrt{\frac{2d}{m \cdot d/2}} = \frac{2}{\sqrt{m}}. \qquad \blacksquare$$

---

## 4. Lemma 1: Partition-Independent Full-Rank Projection of $\mathrm{PER}_n$ and $\mathrm{DET}_n$

This is the key algebraic construction that bypasses the $m \le 4$ Hall-split barrier of naive row restrictions on $\mathrm{PER}_n$ and works simultaneously over every field $\mathbb{F}$ (including $\operatorname{char}(\mathbb{F}) = 2$) and for both $\mathrm{PER}_n$ and $\mathrm{DET}_n$.

### Lemma 1 (Partition-Independent Full-Rank Projection)
Let $\mathbb{F}$ be an arbitrary field, let $n \ge 4$, let $d := 2\lfloor n/4 \rfloor \ge 2$ (even), and let $c := n - 2d \in \{0, 1, 2, 3\}$. Fix any disjoint decomposition $[n] = A \sqcup B \sqcup C$ with $|A| = |B| = d$ and $|C| = c$, and fix bijections $A = \{r_1, \dots, r_d\}$, $B = \{r'_1, \dots, r'_d\}$, $C = \{r''_1, \dots, r''_c\}$. Let $Z = Z_1 \sqcup \dots \sqcup Z_d$ with $Z_a = \{z_{a,1}, z_{a,2}\}$, let $Y = (y_{i,j})_{1 \le i \le d,\, 1 \le j \le 2d}$ be $2d^2$ fresh formal indeterminates over $\mathbb{F}$, and set $\mathbb{K} := \mathbb{F}(Y)$.

Define the $n \times n$ matrix $M_A(Z, Y)$ over $\mathbb{K}[Z]$ as follows:
- For each $a \in [d]$, row $r_a$ has $z_{a,1}$ in column $2a - 1$, $z_{a,2}$ in column $2a$, and $0$ in all other columns.
- For each $i \in [d]$, row $r'_i$ has $y_{i,j}$ in column $j$ for $1 \le j \le 2d$, and $0$ in columns $2d + 1, \dots, n$.
- For each $\ell \in [c]$, row $r''_\ell$ has $1$ in column $2d + \ell$, and $0$ in all other columns.

Let $Q_{\mathrm{PER}, A}(Z, Y) := \mathrm{PER}_n(M_A(Z, Y))$ and $Q_{\mathrm{DET}, A}(Z, Y) := \mathrm{DET}_n(M_A(Z, Y))$. Then:
1. Both $Q_{\mathrm{PER}, A}(Z, Y)$ and $Q_{\mathrm{DET}, A}(Z, Y)$ belong to $\mathbb{K}_{\mathrm{sm}}[Z_1, \dots, Z_d]$ (with all coefficients in $\mathbb{F}[Y]$).
2. For **every** balanced word $w \in \{-1, +1\}^d$ with $w_{[d]} = 0$,
   $$\mathrm{rk}_w\!\big(Q_{\mathrm{PER}, A}(Z, Y)\big) = \mathrm{rk}_w\!\big(Q_{\mathrm{DET}, A}(Z, Y)\big) = 1.$$

*Proof.*
(1) In $M_A(Z, Y)$, the $c$ rows of $C$ form an identity block $I_c$ on columns $\{2d+1, \dots, n\}$ and are $0$ elsewhere, while the remaining $2d$ rows of $A \sqcup B$ are $0$ on columns $\{2d+1, \dots, n\}$. Thus permuting rows into the order $(r_1, \dots, r_d, r'_1, \dots, r'_d, r''_1, \dots, r''_c)$ leaves $\mathrm{PER}_n$ unchanged and multiplies $\mathrm{DET}_n$ by a global sign $\sigma_A \in \{-1, +1\}$ independent of $Z$ and $Y$, reducing to the top-left $2d \times 2d$ submatrix $M(Z, Y)$ formed by rows $A \sqcup B$ and columns $[2d]$. For each $a \in [d]$, row $a$ of $M(Z, Y)$ has nonzero entries only in columns $\{2a - 1, 2a\}$, namely $z_{a,1}$ and $z_{a,2}$. Hence every nonzero permutation term selects exactly one variable from each $Z_a$ ($a \in [d]$) and multiplies it by a degree-$d$ polynomial in $\mathbb{F}[Y]$ (a $d \times d$ permanent or signed $d \times d$ minor of $Y$). Thus $Q_{\mathrm{PER}, A}, Q_{\mathrm{DET}, A} \in \mathbb{F}[Y]_{\mathrm{sm}}[Z_1, \dots, Z_d] \subseteq \mathbb{K}_{\mathrm{sm}}[Z_1, \dots, Z_d]$.

(2) Fix an arbitrary balanced word $w \in \{-1, +1\}^d$ with $w_{[d]} = 0$. Write $P := \mathcal{P}_w([d]) = \{p_1, \dots, p_{d/2}\}$ and $N := \mathcal{N}_w([d]) = \{q_1, \dots, q_{d/2}\}$. Consider the polynomial $\Delta_w(Y) := \det(\mathcal{M}_{P|N}(Q(Z, Y))) \in \mathbb{F}[Y]$ (where $Q$ is either $Q_{\mathrm{PER}, A}$ or $Q_{\mathrm{DET}, A}$). To show $\Delta_w(Y) \ne 0$ in $\mathbb{F}[Y]$ (and hence invertible in $\mathbb{K} = \mathbb{F}(Y)$, giving $\operatorname{rank}_{\mathbb{K}}(\mathcal{M}_{P|N}(Q)) = 2^{d/2}$, i.e., $\mathrm{rk}_w(Q) = 1$), it suffices to exhibit a single evaluation $Y_0 \in \{0, 1\}^{d \times 2d} \subseteq \mathbb{F}^{d \times 2d}$ such that $\Delta_w(Y_0) = \det(\mathcal{M}_{P|N}(Q(Z, Y_0))) \ne 0$ in $\mathbb{F}$.

Define $Y_0 \in \{0, 1\}^{d \times 2d}$ by dedicating rows $2t - 1$ and $2t$ of $Y_0$ to the pair $(p_t, q_t)$ for each $t \in \{1, \dots, d/2\}$:
- row $2t - 1$ of $Y_0$ has $1$ in columns $2p_t - 1$ and $2q_t - 1$, and $0$ elsewhere;
- row $2t$ of $Y_0$ has $1$ in columns $2p_t$ and $2q_t$, and $0$ elsewhere.

Permuting the $2d$ rows of $M(Z, Y_0)$ into the $d/2$ consecutive 4-tuples $(p_t, q_t, d + 2t - 1, d + 2t)$ and the $2d$ columns into $(2p_t - 1, 2p_t, 2q_t - 1, 2q_t)$ for $t = 1, \dots, d/2$ transforms $M(Z, Y_0)$ into the block-diagonal matrix $\mathrm{diag}(B_1, \dots, B_{d/2})$, where each $4 \times 4$ block is
$$B_t = \begin{pmatrix}
z_{p_t, 1} & z_{p_t, 2} & 0 & 0 \\
0 & 0 & z_{q_t, 1} & z_{q_t, 2} \\
1 & 0 & 1 & 0 \\
0 & 1 & 0 & 1
\end{pmatrix}.$$
Direct expansion over the $4!$ permutations of $B_t$ shows that exactly two permutations contribute nonzero products: $(1, 4, 3, 2)$ (a single transposition, sign $-1$) and $(2, 3, 1, 4)$ (a $3$-cycle, sign $+1$). Hence:
$$\mathrm{PER}_4(B_t) = z_{p_t, 1} z_{q_t, 2} + z_{p_t, 2} z_{q_t, 1}, \qquad \mathrm{DET}_4(B_t) = -z_{p_t, 1} z_{q_t, 2} + z_{p_t, 2} z_{q_t, 1}.$$
Consequently, there is a sign $\varepsilon \in \{-1, +1\}$ (with $\varepsilon = 1$ for $\mathrm{PER}_n$) such that
$$Q_{\mathrm{PER}, A}(Z, Y_0) = \prod_{t=1}^{d/2} \big(z_{p_t, 1} z_{q_t, 2} + z_{p_t, 2} z_{q_t, 1}\big), \qquad Q_{\mathrm{DET}, A}(Z, Y_0) = \varepsilon \prod_{t=1}^{d/2} \big(-z_{p_t, 1} z_{q_t, 2} + z_{p_t, 2} z_{q_t, 1}\big).$$
Ordering the row monomials $\mathcal{M}_P$ by $(p_1, \dots, p_{d/2})$ and the column monomials $\mathcal{M}_N$ by $(q_1, \dots, q_{d/2})$ yields the Kronecker factorizations
$$\mathcal{M}_{P|N}\big(Q_{\mathrm{PER}, A}(Z, Y_0)\big) = \bigotimes_{t=1}^{d/2} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \mathcal{M}_{P|N}\big(Q_{\mathrm{DET}, A}(Z, Y_0)\big) = \varepsilon \bigotimes_{t=1}^{d/2} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.$$
Each $2 \times 2$ factor is a signed permutation matrix with determinant $\pm 1$, so both $2^{d/2} \times 2^{d/2}$ matrices are signed permutation matrices with determinant in $\{-1, +1\}$. Because $\pm 1 \ne 0$ in **every** field $\mathbb{F}$ (including $\operatorname{char}(\mathbb{F}) = 2$, where $-1 = 1 \ne 0$), we conclude $\Delta_w(Y_0) = \pm 1 \ne 0$, hence $\Delta_w(Y) \ne 0$ in $\mathbb{F}[Y]$ and $\mathrm{rk}_w(Q(Z, Y)) = 1$ over $\mathbb{K} = \mathbb{F}(Y)$. $\blacksquare$

*(Remark: Setting $A = \{1, \dots, d\}$, $B = \{d+1, \dots, 2d\}$, $C = \{2d+1, \dots, n\}$ yields the canonical projection $M(Z, Y)$ used in Theorem 1; allowing arbitrary $A \in \binom{U}{d}$ yields Theorem 2.)*

---

## 5. Lemma 2: Laminar Decomposition and Substitution Preservation

We give a self-contained, gap-free proof of Arvind–Raja's proof-tree-type decomposition (Theorem 32 `\label{thm:sm-pt-decom}`, L1488–1506) via laminar uniqueness, and show that applying the projection $X \mapsto M(Z, Y)$ to each summand $C_i$ produces a set-multilinear circuit over $\mathbb{K}[Z_1, \dots, Z_d]$ of size $\le s$ with a unique proof-tree type on $[d]$.

### Lemma 2 (Laminar Uniqueness, Decomposition, and Projection Collapse)
Let $C$ be a set-multilinear circuit of size $s$ over $\mathbb{F}[X_1, \dots, X_n]$ (arbitrary-fanin weighted $+$ gates, fanin-2 $\times$ gates, leaves in $X \cup \mathbb{F}$) computing a set-multilinear polynomial $f \in \mathbb{F}_{\mathrm{sm}}[X_1, \dots, X_n]$, and suppose the distinct proof-tree types occurring in $C$ are $T_1, \dots, T_t$. Let $M(Z, Y) = M_{[d]}(Z, Y)$ be the projection of Lemma 1 ($d = 2\lfloor n/4 \rfloor$, $\mathbb{K} = \mathbb{F}(Y)$). Then there exist weighted set-multilinear circuits $\widetilde{C}_1, \dots, \widetilde{C}_t$ over $\mathbb{K}[Z_1, \dots, Z_d]$ such that:
1. $f(M(Z, Y)) = \sum_{i=1}^t \widetilde{C}_i(Z)$ as a formal polynomial identity in $\mathbb{K}[Z_1, \dots, Z_d]$;
2. each $\widetilde{C}_i$ has no degree-$0$ gates ($I_v = \emptyset$), has at most $s$ gates (and at most $s$ $\times$-gates), and either computes the zero polynomial or has a **unique** proof-tree type $\widetilde{T}_i$ on $[d]$ (every gate $v$ of $\widetilde{C}_i$ has index set $J_v \in \mathcal{L}(\widetilde{T}_i)$, and every $\times$-gate $v = v_1 \times v_2$ splits $J_v$ into the exact child-pair of $J_v$ in $\widetilde{T}_i$).

*Proof.*
**Step 1 (Elimination of degree-$0$ and zero gates).** Any gate $v$ in $C$ with $I_v = \emptyset$ computes a scalar $c_v \in \mathbb{F}$, evaluated bottom-up. For every $\times$-gate $v = v_1 \times v_2$ with $I_{v_1} = \emptyset$ and $I_{v_2} \ne \emptyset$, replace $v$ by a unary weighted $+$-gate $v = c_{v_1} \cdot v_2$ (preserving $I_v = I_{v_2}$); similarly if $I_{v_2} = \emptyset$ and $I_{v_1} \ne \emptyset$. Delete all $I_v = \emptyset$ gates, all leaves labeled $0$, and all zero-weight wires; iteratively delete any $\times$-gate that lost an input and any $+$-gate with no remaining inputs, and restrict to gates reachable from the output gate $v_{\mathrm{out}}$ (which has $I_{v_{\mathrm{out}}} = [n] \ne \emptyset$; if $v_{\mathrm{out}}$ itself is deleted, then $f \equiv 0$ and taking $\widetilde{C}_i \equiv 0$ satisfies Lemma 2 trivially). Otherwise, every remaining gate has $I_v \ne \emptyset$, no empty $+$-gates remain, the polynomial computed at $v_{\mathrm{out}}$ is unchanged, the gate count is $\le s$, and the set of proof-tree types is a subset of $\{T_1, \dots, T_t\}$ (deleting zero-valued gates/wires can only remove proof trees).

**Step 2 (Laminar uniqueness and decomposition $C = \sum_{i=1}^t C_i$).** For any full binary tree $T$ on $[n]$, let $\mathcal{L}(T) := \{I_u : u \in T\} \subseteq 2^{[n]} \setminus \{\emptyset\}$. Note that $\mathcal{L}(T)$ is a *laminar family*: for any $U, V \in \mathcal{L}(T)$, either $U \subseteq V$, $V \subseteq U$, or $U \cap V = \emptyset$.

*Claim (Laminar Uniqueness).* For any internal node label $I \in \mathcal{L}(T)$ with children $L, R$ in $T$ ($L \sqcup R = I$), if $A, B \in \mathcal{L}(T)$ satisfy $A \sqcup B = I$, then $\{A, B\} = \{L, R\}$. Consequently, if $T'$ is any full binary tree on $[n]$ with $\mathcal{L}(T') \subseteq \mathcal{L}(T)$, then $T' = T$.

*Proof of Claim.* Since $A \subsetneq I$ and $A \in \mathcal{L}(T)$, the node $A$ in $T$ is a proper descendant of $I$, hence lies in either the subtree rooted at $L$ or the subtree rooted at $R$; without loss of generality, $A \subseteq L$. Then $B = I \setminus A \supseteq R$. Likewise, $B \subsetneq I$ and $B \in \mathcal{L}(T)$ imply $B$ is a proper descendant of $I$ (so $B \subseteq L$ or $B \subseteq R$); since $B \cap R = R \ne \emptyset$, we cannot have $B \subseteq L$, forcing $B \subseteq R$, hence $B = R$ and $A = L$. Induction on $|I|$ from $[n]$ downward gives $T' = T$. $\triangle$

Now for each $i \in [t]$, form a circuit $C_i$ from $C$ by deleting every gate $v$ with $I_v \notin \mathcal{L}(T_i)$ together with all incident wires, and iteratively deleting any $\times$-gate that lost an input (setting it to $0$) and any $+$-gate with no remaining inputs. By construction, $C_i$ has at most $s$ gates, and every surviving gate $v$ has $I_v \in \mathcal{L}(T_i)$; by the Claim, every surviving $\times$-gate $v = v_1 \times v_2$ satisfies $\{I_{v_1}, I_{v_2}\} = \{L_{T_i}(I_v), R_{T_i}(I_v)\}$. Consider any proof tree $\tau$ of $C$: if $\mathrm{type}(\tau) = T_i$, then every gate of $\tau$ has index set in $\mathcal{L}(T_i)$, so $\tau$ survives intact in $C_i$. Conversely, if $\tau$ survives in $C_j$, then $\mathcal{L}(\mathrm{type}(\tau)) \subseteq \mathcal{L}(T_j)$, so by the Claim $\mathrm{type}(\tau) = T_j$ and thus $j = i$. Hence the proof trees of $C$ are partitioned bijectively across $C_1, \dots, C_t$, establishing $f(X) = \sum_{i=1}^t C_i(X)$ as a formal polynomial identity in $\mathbb{F}[X]$.

**Step 3 (Projection collapse under $\rho : X \mapsto M(Z, Y)$).** Apply the $\mathbb{F}$-algebra homomorphism $\rho : \mathbb{F}[X] \to \mathbb{K}[Z]$ sending $X \mapsto M(Z, Y)$ to the identity $f(X) = \sum_{i=1}^t C_i(X)$. In each $C_i$, every variable in $X_{d+1}, \dots, X_n$ maps to a constant in $\mathbb{F}[Y] \subseteq \mathbb{K}$, and every variable in $X_a$ ($a \in [d]$) maps to $z_{a,1}$, $z_{a,2}$, or $0$. Define the restricted index set of every gate $v$ of $C_i$ by $J_v := I_v \cap [d] \subseteq [d]$.
- Every gate $v$ with $J_v = \emptyset$ computes a scalar $c_v \in \mathbb{F}[Y] \subseteq \mathbb{K}$.
- Every $\times$-gate $v = v_1 \times v_2$ with $J_{v_1} = \emptyset$ and $J_{v_2} \ne \emptyset$ becomes a unary weighted $+$-gate $v = c_{v_1} \cdot v_2$ over $\mathbb{K}$ with $J_v = J_{v_2}$ (and symmetrically if $J_{v_2} = \emptyset, J_{v_1} \ne \emptyset$).
- Delete all $J_v = \emptyset$ gates, all zero-valued leaves/wires, and iteratively delete any $\times$-gate missing an input and any $+$-gate with no remaining inputs, yielding a weighted set-multilinear circuit $\widetilde{C}_i$ over $\mathbb{K}[Z_1, \dots, Z_d]$ of size $\le s$ (at most $s$ $\times$-gates, no empty $+$-gates) computing $C_i(M(Z, Y))$.

Let $\mathcal{L}_i := \{I \cap [d] : I \in \mathcal{L}(T_i),\; I \cap [d] \ne \emptyset\}$. Since $\mathcal{L}(T_i)$ is laminar on $[n]$, $\mathcal{L}_i$ is laminar on $[d]$ and contains $[d]$ as well as every singleton $\{a\}$ ($a \in [d]$). Moreover, for every $J \in \mathcal{L}_i$ with $|J| \ge 2$, the family $\{I \in \mathcal{L}(T_i) : I \cap [d] = J\}$ is linearly ordered by inclusion (by laminarity, as all its members contain $J \ne \emptyset$), so it has a unique inclusion-minimal element $I^*(J) \in \mathcal{L}(T_i)$. Let $L, R$ be the children of $I^*(J)$ in $T_i$. Both $L \cap [d]$ and $R \cap [d]$ must be nonempty (otherwise one of $L, R$ would satisfy $I' \cap [d] = J$ with $|I'| < |I^*(J)|$, contradicting minimality of $I^*(J)$), so $J = (L \cap [d]) \sqcup (R \cap [d])$ is a nontrivial binary split in $\mathcal{L}_i$. Hence $\mathcal{L}_i = \mathcal{L}(\widetilde{T}_i)$ for a unique full binary tree $\widetilde{T}_i$ on $[d]$. Furthermore, for any strictly larger $I \in \mathcal{L}(T_i)$ with $I \cap [d] = J$ and children $L', R'$ in $T_i$, laminarity forces $I^*(J)$ to lie inside one of $L', R'$ (say $I^*(J) \subseteq L'$), giving $J \subseteq L' \cap [d] \subseteq I \cap [d] = J$ and hence $R' \cap [d] = \emptyset$; therefore every $\times$-gate with index set $I \supsetneq I^*(J)$ collapsed to a unary $+$-gate. Consequently, every surviving $\times$-gate $v = v_1 \times v_2$ of $\widetilde{C}_i$ (which has $J_{v_1}, J_{v_2} \ne \emptyset$) must satisfy $I_v = I^*(J_v)$ in $C_i$, so its children split $J_v$ into the exact child-pair of $J_v$ in $\widetilde{T}_i$, and every proof tree of $\widetilde{C}_i$ has type $\widetilde{T}_i$. $\blacksquare$

---

## 6. Lemma 3: Direct LCA-Closure Tree-Cluster Factorization for DAGs

Instead of converting each unique-proof-tree-type circuit $\widetilde{C}_i$ to a formula of size $s^{O(\log d)}$ via Arvind–Raja Lemma 29 (`lem:uni_pt_dr`, which loses a $\log n$ factor in the exponent), we directly factor any unique-proof-tree-type **DAG** across an LCA-closed cut set $M^*$ of size $\le 2d/r$.

### Lemma 3 (Direct LCA-Closure Tree-Cluster Factorization)
Let $\widetilde{C}$ be a weighted set-multilinear circuit (DAG) of size $\le s$ over $\mathbb{K}[Z_1, \dots, Z_d]$ (with no degree-$0$ gates and no empty $+$-gates) having unique proof-tree type $T$ (a full binary tree on $[d]$ with root $r_T$). Let $r$ be an integer with $2 \le r \le d/2$. Then there exists a subset $M^* \subseteq V(T)$ of internal nodes of $T$ (depending only on $T$ and $r$) and a partition $\{L_u : u \in M^*\}$ of $[d]$ (allowing some $L_u = \emptyset$) such that:
1. $r_T \in M^*$ and $|M^*| \le \frac{2d}{r}$;
2. for every $u \in M^*$, $|L_u| \le 2r - 2 < 2r$;
3. the subset of large clusters $B := \{u \in M^* : |L_u| \ge r/4\}$ satisfies $|B| > \frac{d}{4r}$;
4. the polynomial computed by $\widetilde{C}$ admits an exact sum-of-products representation
   $$\widetilde{C}(Z) = \sum_{a=1}^{N} \;\prod_{u \in M^*} g_{a, u}(Z_{L_u}),$$
   with $N \le s^{|M^*|-1} \le s^{2d/r}$ and $g_{a, u} \in \mathbb{K}_{\mathrm{sm}}[Z_{L_u}]$ for every $a \in [N]$ and $u \in M^*$.

*Proof.*
**Step 1 (Greedy marking and LCA closure).** Maintain a set of marked leaves (initially empty) and a set $M \subseteq V(T)$ (initially empty). For any node $u \in V(T)$, let $c(u)$ denote the current number of unmarked leaves in the subtree $T_u$ (i.e., leaves in $I_u$ not belonging to $I_w$ for any $w \in M$). While $c(r_T) \ge r$:
- Choose a deepest node $u \in V(T)$ such that $c(u) \ge r$.
- Since $r \ge 2$ and every leaf has $c \le 1 < r$, $u$ is an internal node ($|I_u| \ge 2$). By maximality of depth, both children $u_1, u_2$ of $u$ satisfy $c(u_1), c(u_2) \le r - 1$, so
  $$r \le c(u) = c(u_1) + c(u_2) \le 2r - 2.$$
- Add $u$ to $M$ and mark all currently unmarked leaves in $I_u$ (reducing $c(w)$ by $c(u)$ for $u$ and every ancestor of $u$).

When the loop terminates, let $k := |M|$. Since $r \le d/2$, the loop runs at least once ($k \ge 1$). Because each of the $k$ steps newly marks at least $r$ distinct leaves, $k r \le d$, so $k \le \lfloor d/r \rfloor$. Moreover, the number of remaining unmarked leaves is $c_{\mathrm{rem}} \le r - 1$.

Now define $M^* := \mathrm{LCA}_T(M) \cup \{r_T\}$, where $\mathrm{LCA}_T(M) := \{\mathrm{LCA}_T(u, v) : u, v \in M\}$. Every node in $M^*$ is an internal node of $T$ (since every node in $M$ is internal and ancestors of internal nodes are internal). To bound $|M^*|$, order $M = \{u_1, \dots, u_k\}$ in DFS pre-order of $T$. For any $1 \le i < j \le k$, let $w = \mathrm{LCA}_T(u_i, u_j)$: either $w = u_i \in M$, or $u_i$ lies in the left subtree of $w$ and $u_j$ lies in the right subtree of $w$. In the latter case, letting $p \in [i, j - 1]$ be the largest index with $u_p$ in the left subtree of $w$, $u_{p+1}$ lies in the right subtree of $w$ and hence $w = \mathrm{LCA}_T(u_p, u_{p+1})$. Thus $\mathrm{LCA}_T(M) = M \cup \{\mathrm{LCA}_T(u_p, u_{p+1}) : 1 \le p \le k - 1\}$, so $|\mathrm{LCA}_T(M)| \le 2k - 1$ and $|M^*| \le 2k \le \frac{2d}{r}$, proving (1).

**Step 2 (Cluster sizes and large-cluster count).** For each $u \in M^*$, let $\mathrm{ch}_{M^*}(u)$ be the set of maximal proper descendants of $u$ in $M^*$. Because $M^*$ is LCA-closed and $T$ is a binary tree, $|\mathrm{ch}_{M^*}(u)| \le 2$ (two incomparable elements of $M^*$ in the same child subtree of $u$ would have their LCA inside that child subtree, contradicting maximality), and distinct elements of $\mathrm{ch}_{M^*}(u)$ have disjoint index sets strictly contained in $I_u$. Define
$$L_u := I_u \setminus \bigcup_{u' \in \mathrm{ch}_{M^*}(u)} I_{u'} \qquad (u \in M^*).$$
Since $r_T \in M^*$, $\{L_u : u \in M^*\}$ is a partition of $[d]$.

We verify $|L_u| \le 2r - 2$ for every $u \in M^*$:
- Note first that in the greedy loop, once a node $w$ is added to $M$, every leaf in $I_w$ becomes marked, so no proper descendant of $w$ can ever be added to $M$ at a later iteration. Hence every proper descendant $u' \in M$ of $w$ was already added *before* $w$.
- If $u \in M$, then every leaf in $L_u$ lies outside $I_{u'}$ for every proper descendant $u' \in M$ of $u$, so it was still unmarked immediately before $u$ was selected; hence $|L_u| \le c(u) \le 2r - 2$.
- If $u \in M^* \setminus M$ has a lowest ancestor $w \in M$, then every leaf in $L_u$ lies in $I_w$ and outside $I_{u'}$ for all proper descendants $u' \in M$ of $u$ (and cannot lie in any $I_{u''}$ for $u'' \in M$ incomparable with $u$ since $I_u \cap I_{u''} = \emptyset$ by laminarity). Thus every leaf in $L_u$ was still unmarked immediately before $w$ was selected, giving $|L_u| \le c(w) \le 2r - 2$.
- If $u \in M^* \setminus M$ has no ancestor in $M$, then every leaf in $L_u$ remained unmarked when the loop terminated, so $|L_u| \le c_{\mathrm{rem}} \le r - 1 \le 2r - 2$.

This proves (2). For (3), let $B := \{u \in M^* : |L_u| \ge r/4\}$. Every $u \in B$ satisfies $|L_u| \le 2r - 2 < 2r$ and every $u \in M^* \setminus B$ satisfies $|L_u| < r/4$. Summing over $M^*$ and using $|M^*| \le \frac{2d}{r}$:
$$d = \sum_{u \in B} |L_u| + \sum_{u \in M^* \setminus B} |L_u| < 2r |B| + \frac{r}{4} |M^*| \le 2r |B| + \frac{d}{2},$$
whence $2r |B| > \frac{d}{2}$, i.e., $|B| > \frac{d}{4r}$.

**Step 3 (Exact DAG factorization across $M^*$).** Assume $s \ge 1$ (if $s = 0$, $\widetilde{C} \equiv 0$ and (4) holds with $N = 0$). Let $v_{\mathrm{out}}$ be the output gate of $\widetilde{C}$. Define $S_{r_T} := \{v_{\mathrm{out}}\}$, and for each $u \in M^* \setminus \{r_T\}$ define
$$S_u := \{v \in \widetilde{C} : v \text{ is a }\times\text{-gate with } J_v = I_u\}.$$
Notice that $|S_{r_T}| = 1$ and $|S_u| \le s$ for all $u \in M^* \setminus \{r_T\}$ (indeed the sets $S_u$ are pairwise disjoint subsets of the $\times$-gates of $\widetilde{C}$).

By distributivity of multiplication over addition, $\widetilde{C}(Z) = \sum_{\tau \in \mathcal{P}(\widetilde{C})} \mathrm{val}(\tau)$, where $\mathcal{P}(\widetilde{C})$ is the set of all proof trees of $\widetilde{C}$ rooted at $v_{\mathrm{out}}$ and $\mathrm{val}(\tau)$ is the monomial (with scalar coefficient) computed by $\tau$. Let $\tau \in \mathcal{P}(\widetilde{C})$ be any proof tree. Since $\tau$ has proof-tree type $T$ and every $u \in M^* \setminus \{r_T\}$ has $|I_u| \ge 2$ (so no variable leaf has index set $I_u$), the gates of $\tau$ with index set $I_u$ form a finite directed chain of $+$-gates terminating at a **unique** $\times$-gate $v_u(\tau) \in S_u$ (whose two children in $\tau$ have strictly smaller index sets in $\mathcal{L}(T)$). Thus if any $S_u = \emptyset$, then $\mathcal{P}(\widetilde{C}) = \emptyset$ and $\widetilde{C} \equiv 0$, so (4) holds trivially with $N = 0$.

Assume $S_u \ne \emptyset$ for all $u \in M^*$. Partition $\mathcal{P}(\widetilde{C}) = \bigsqcup_{\vec{v} \in \prod_{u \in M^*} S_u} \mathcal{P}(\vec{v})$, where $\mathcal{P}(\vec{v}) := \{\tau \in \mathcal{P}(\widetilde{C}) : v_u(\tau) = v_u \;\forall u \in M^*\}$. Fix any tuple $\vec{v} = (v_u)_{u \in M^*} \in \prod_{u \in M^*} S_u$. For each $u \in M^*$, define $\mathcal{P}_u\big(v_u; (v_{u'})_{u' \in \mathrm{ch}_{M^*}(u)}\big)$ to be the set of all partial proof trees $\tau_u$ of $\widetilde{C}$ obtained by starting top-down at $v_u$, choosing one incoming wire at every $+$-gate and both incoming wires at every $\times$-gate, **stopping** whenever a gate in $\bigcup_{u' \in \mathrm{ch}_{M^*}(u)} S_{u'}$ is reached, and requiring that for each $u' \in \mathrm{ch}_{M^*}(u)$ the boundary gate reached in $S_{u'}$ is precisely $v_{u'}$ (never another gate in $S_{u'} \setminus \{v_{u'}\}$).

Observe that for each $u' \in M^* \setminus \{r_T\}$, because every gate in $S_{u'}$ is a $\times$-gate whose children have strictly smaller index sets than $I_{u'}$, no gate in $S_{u'}$ can appear strictly below another gate in $S_{u'}$; meanwhile, since $\widetilde{C}$ is an acyclic DAG with no empty $+$-gates and $|I_{u'}| \ge 2$, every $+$-gate with index set $I_{u'}$ lies strictly above $S_{u'}$ and strictly below its parent $u \in M^*$, hence belongs exclusively to the region of $u$. Therefore, cutting any $\tau \in \mathcal{P}(\vec{v})$ at the boundary vertices $\{v_{u'} : u' \in M^* \setminus \{r_T\}\}$ partitions the edges and variable leaves of $\tau$ bijectively into a tuple $(\tau_u)_{u \in M^*} \in \prod_{u \in M^*} \mathcal{P}_u\big(v_u; (v_{u'})_{u' \in \mathrm{ch}_{M^*}(u)}\big)$, with:
- the leaves of $\tau_u$ having index set exactly $L_u$, and
- $\mathrm{val}(\tau) = \prod_{u \in M^*} \mathrm{val}(\tau_u)$ (where boundary vertices $v_{u'}$ in $\tau_u$ are evaluated to $1$).

Conversely, gluing any tuple $(\tau_u)_{u \in M^*}$ at the shared boundary vertices $\{v_{u'}\}$ produces a unique valid proof tree $\tau \in \mathcal{P}(\vec{v})$. Setting
$$g_u\!\big(v_u;\, (v_{u'})_{u' \in \mathrm{ch}_{M^*}(u)}\big) := \sum_{\tau_u \in \mathcal{P}_u(v_u;\, (v_{u'}))} \mathrm{val}(\tau_u) \in \mathbb{K}_{\mathrm{sm}}[Z_{L_u}]$$
(which equals the polynomial computed at $v_u$ in $\widetilde{C}$ upon overriding $v_{u'} \mapsto 1$ and $S_{u'} \setminus \{v_{u'}\} \mapsto 0$ for every $u' \in \mathrm{ch}_{M^*}(u)$), we obtain
$$\widetilde{C}(Z) = \sum_{\vec{v} \in \prod_{u \in M^*} S_u} \;\prod_{u \in M^*} g_u\!\big(v_u;\, (v_{u'})_{u' \in \mathrm{ch}_{M^*}(u)}\big).$$
The number of summands is $N = \prod_{u \in M^*} |S_u| = \prod_{u \in M^* \setminus \{r_T\}} |S_u| \le s^{|M^*| - 1} \le s^{2d/r}$ (since $s \ge 1$). $\blacksquare$

---

## 7. Proof of Theorem 1 and Corollaries 1a, 1b, 1c

### Proof of Theorem 1
Let $C$ be a set-multilinear circuit of size $s$ over $\mathbb{F}$ computing $f \in \{\mathrm{PER}_n, \mathrm{DET}_n\}$ with at most $t \ge 1$ distinct proof-tree types $T_1, \dots, T_t$, let $d = 2\lfloor n/4 \rfloor$, and let $r \in \mathbb{Z}$ satisfy $256 \le r \le d/2$ and $\frac{d}{r} > 20\log_2(t\sqrt{2d})$. Note $s \ge 1$ since $f \not\equiv 0$.

Apply Lemma 2 with the projection $M(Z, Y) = M_{[d]}(Z, Y)$ of Lemma 1 over $\mathbb{K} = \mathbb{F}(Y)$:
$$Q(Z, Y) := f(M(Z, Y)) = \sum_{i=1}^t \widetilde{C}_i(Z),$$
where each $\widetilde{C}_i$ has size $\le s$ and either computes $0$ or has unique proof-tree type $\widetilde{T}_i$ on $[d]$.

Draw a word $w \in \{-1, +1\}^d$ uniformly at random. Fix any $i \in [t]$ for which $\widetilde{C}_i \not\equiv 0$, and apply Lemma 3 to $\widetilde{C}_i$ with parameter $r$: we obtain $M_i^*$, the partition $\{L_u : u \in M_i^*\}$ of $[d]$ with $|M_i^*| \le \frac{2d}{r}$, the large-cluster set $B_i = \{u \in M_i^* : |L_u| \ge r/4\}$ of size $b_i := |B_i| > \frac{d}{4r}$, and a sum-of-products expansion of $\widetilde{C}_i$ with $N_i \le s^{2d/r}$ terms.

For each $u \in B_i$, let $I_u := \mathbf{1}\big[|w_{L_u}| \le \frac{\sqrt{r}}{16}\big]$. Since $|L_u| \ge \frac{r}{4} \ge 64$, we have $\frac{\sqrt{r}}{16} \le \frac{\sqrt{|L_u|}}{8}$, so Lemma 4(2) gives
$$\Pr[I_u = 1] \le \Pr\!\left[|w_{L_u}| \le \frac{\sqrt{|L_u|}}{8}\right] < \frac{1}{4}.$$
Because the sets $\{L_u : u \in B_i\}$ are pairwise disjoint, the indicator variables $\{I_u : u \in B_i\}$ are mutually independent. By Lemma 4(3),
$$\Pr\!\left[\sum_{u \in B_i} I_u \ge \frac{b_i}{2}\right] < 2^{-b_i / 5} < 2^{-\frac{d}{20 r}}.$$
Whenever $\sum_{u \in B_i} I_u < \frac{b_i}{2}$, strictly more than $\frac{b_i}{2} > \frac{d}{8r}$ clusters $u \in B_i$ satisfy $|w_{L_u}| > \frac{\sqrt{r}}{16}$, and therefore
$$\sum_{u \in M_i^*} |w_{L_u}| > \frac{d}{8r} \cdot \frac{\sqrt{r}}{16} = \frac{d}{128\sqrt{r}}.$$
Applying Lemma 0(2)–(3) to the $N_i \le s^{2d/r}$ product summands of $\widetilde{C}_i$ gives, on this event,
$$\mathrm{rk}_w(\widetilde{C}_i) \le s^{2d/r} \cdot 2^{-\frac{1}{2}\sum_{u \in M_i^*} |w_{L_u}|} < s^{2d/r} \cdot 2^{-\frac{d}{256\sqrt{r}}}.$$
(This strict inequality holds trivially with probability $1$ if $\widetilde{C}_i \equiv 0$, since $s \ge 1$.)

Now take a union bound over all $i \in [t]$: the probability that *any* $i \in [t]$ fails the rank bound is strictly less than $t \cdot 2^{-\frac{d}{20r}}$. By our hypothesis $\frac{d}{r} > 20\log_2(t\sqrt{2d})$ and Lemma 4(1),
$$t \cdot 2^{-\frac{d}{20 r}} < \frac{1}{\sqrt{2d}} \le \frac{\binom{d}{d/2}}{2^d} = \Pr\big[w_{[d]} = 0\big].$$
Consequently, there exists a balanced word $w \in \{-1, +1\}^d$ with $w_{[d]} = 0$ for which every $\widetilde{C}_i$ obeys the rank bound simultaneously. Combining Lemma 1(2) with Lemma 0(2) yields
$$1 = \mathrm{rk}_w(Q(Z, Y)) \le \sum_{i=1}^t \mathrm{rk}_w(\widetilde{C}_i) < t \cdot s^{2d/r} \cdot 2^{-\frac{d}{256\sqrt{r}}}.$$
Rearranging and taking the $\frac{r}{2d}$-th power gives
$$s > \frac{2^{\frac{\sqrt{r}}{512}}}{t^{\frac{r}{2d}}}.$$
Finally, since $d \ge 2r \ge 512$, we have $\sqrt{2d} > 1$, so $\frac{d}{r} > 20\log_2(t\sqrt{2d}) > 20\log_2 t$, whence $t^{\frac{r}{2d}} < 2^{1/40} < 2$. Therefore $s > \frac{1}{2}\cdot 2^{\sqrt{r}/512}$. $\blacksquare$

### Proofs of Corollaries 1a and 1b
- **Corollary 1a ($t \le C_0 n^c$):** Set $r := \left\lfloor \frac{d}{21\log_2(C_0 n^c \sqrt{2d})} \right\rfloor$. Since $d = \frac{n}{2} - O(1)$, for all sufficiently large $n \ge N_0(C_0, c)$ we have $256 \le r \le d/2$ and $\frac{d}{r} \ge 21\log_2(C_0 n^c \sqrt{2d}) > 20\log_2(t\sqrt{2d})$, while $r = \Theta\!\left(\frac{n}{(c + 1/2)\log_2 n}\right)$. Theorem 1 yields $s > \frac{1}{2}\cdot 2^{\sqrt{r}/512} = 2^{\Omega(\sqrt{n/((c+1)\log n)})}$.
- **Corollary 1b ($t \le 2^{n^\alpha}$, $\alpha \in (0, 1)$):** Set $r := \left\lfloor \frac{d}{21(n^\alpha + \frac{1}{2}\log_2(2d))} \right\rfloor$. For all sufficiently large $n \ge N_0(\alpha)$, $256 \le r \le d/2$ and $\frac{d}{r} > 20\log_2(t\sqrt{2d})$, with $r = \Theta(n^{1-\alpha})$. Theorem 1 gives $s > \frac{1}{2}\cdot 2^{\sqrt{r}/512} = 2^{\Omega(n^{(1-\alpha)/2})}$. $\blacksquare$

### Proof of Corollary 1c (Unrestricted $\sum\mathsf{ROABP}$ for $\mathrm{PER}_n$ and $\mathrm{DET}_n$)
Suppose $f = \sum_{i=1}^t A_i$ ($f \in \{\mathrm{PER}_n, \mathrm{DET}_n\}$), where each $A_i$ is an ordered set-multilinear ABP of width $w_i \le w_{\max}$ with row ordering $\sigma_i \in S_n$ (note $w_{\max} \ge 1$ since $f \not\equiv 0$). Each $A_i(X)$ is a product of $n$ transition matrices $E_{i,1}(X_{\sigma_i(1)}) \cdots E_{i,n}(X_{\sigma_i(n)})$ of dimensions at most $w_{\max} \times w_{\max}$ whose entries are homogeneous linear forms in $X_{\sigma_i(\ell)}$. Applying the projection $X \mapsto M(Z, Y)$ over $\mathbb{K} = \mathbb{F}(Y)$ turns every matrix $E_{i,\ell}$ with $\sigma_i(\ell) \notin [d]$ into a scalar matrix over $\mathbb{K}$. Multiplying consecutive scalar matrices into the adjacent variable layers collapses $A_i(M(Z, Y))$ into an ordered smABP $\widetilde{A}_i(Z)$ over $\mathbb{K}[Z_1, \dots, Z_d]$ of depth $d$ and width $\le w_{\max}$, ordered according to the induced permutation $\tau_i \in S_d$.

Let $q \ge 1$ satisfy $r := \lfloor d/q \rfloor \ge 64$ and $q > 5\log_2(t\sqrt{2d})$. Partition $[d]$ along $\tau_i$ into $q$ consecutive blocks $S_{i,1}, \dots, S_{i,q}$ of exact size $r$ and a tail $S_{i,q+1}$ of size $d - qr \ge 0$. Cutting $\widetilde{A}_i$ at the $q$ layer boundaries $r, 2r, \dots, qr$ (or $q - 1$ boundaries if $qr = d$) expresses $\widetilde{A}_i(Z)$ as a sum of at most $w_{\max}^q$ products $\prod_{j=1}^{q+1} g_{u_{j-1}, u_j}(Z_{S_{i,j}})$ with $g_{u_{j-1}, u_j} \in \mathbb{K}_{\mathrm{sm}}[Z_{S_{i,j}}]$.

For uniformly random $w \in \{-1, +1\}^d$, Lemma 4(2) gives $\Pr[|w_{S_{i,j}}| \le \sqrt{r}/8] < 1/4$ independently for all $j \in [q]$ (since $r \ge 64$). By Lemma 4(3), with probability $> 1 - 2^{-q/5}$, strictly more than $q/2$ blocks satisfy $|w_{S_{i,j}}| > \sqrt{r}/8$, whence $\sum_{j=1}^q |w_{S_{i,j}}| > \frac{q\sqrt{r}}{16}$ and by Lemma 0(2)–(3) (using $\mathrm{rk}_{w|_{S_{i,q+1}}} \le 1$ on the tail),
$$\mathrm{rk}_w(\widetilde{A}_i) < w_{\max}^q \cdot 2^{-\frac{q\sqrt{r}}{32}}.$$
Since $q > 5\log_2(t\sqrt{2d})$, we have $t \cdot 2^{-q/5} < \frac{1}{\sqrt{2d}} \le \Pr[w_{[d]} = 0]$, so by the union bound there exists a balanced $w \in \{-1, +1\}^d$ with $w_{[d]} = 0$ satisfying
$$1 = \mathrm{rk}_w(Q(Z, Y)) < t \cdot w_{\max}^q \cdot 2^{-\frac{q\sqrt{r}}{32}} \implies w_{\max} > \frac{2^{\sqrt{r}/32}}{t^{1/q}} > \frac{1}{2}\cdot 2^{\sqrt{r}/32},$$
where $t^{1/q} < 2^{1/5} < 2$.

Finally, for total width $W = \sum_{i=1}^t w_i \ge \max(t, w_{\max})$ (assuming without loss of generality that every summand $A_i$ is non-empty, i.e., $w_i \ge 1$): if $t \ge 2^{n^{1/3}}$, then $W \ge 2^{n^{1/3}}$. Otherwise $t < 2^{n^{1/3}}$; choose $q := \lceil 6 n^{1/3} \rceil$. For all $n \ge 10^9$, we have $q > 5(n^{1/3} + \frac{1}{2}\log_2(2d)) > 5\log_2(t\sqrt{2d})$ and $r = \lfloor d/q \rfloor \ge \frac{1}{13} n^{2/3} \ge 64$, yielding $W \ge w_{\max} > \frac{1}{2}\cdot 2^{\sqrt{r}/32} = 2^{\Omega(n^{1/3})}$. If instead $t \le C_0 n^c$, choosing $q := \lceil 6\log_2(C_0 n^c \sqrt{2d}) \rceil$ yields $w_{\max} = 2^{\Omega(\sqrt{n/((c+1)\log n)})}$. $\blacksquare$

---

## 8. Proof of Theorem 2 (Balanced-Layer $n^{1/2-\varepsilon}$-Type-Width smABP Lower Bound)

Let $P$ be a set-multilinear ABP over $\mathbb{F}$ computing $f \in \{\mathrm{PER}_n, \mathrm{DET}_n\}$ ($n \ge 16$, $d = 2\lfloor n/4 \rfloor \ge 8$, $c = n - 2d \in \{0, 1, 2, 3\}$), and suppose layer $k \in \{1, \dots, n - 1\}$ has $m = \min(k, n - k) \ge 7$, distinct types $I_1, \dots, I_t \in \binom{[n]}{k}$, and width $W_k = |V_k| = \sum_{j=1}^t |V_{k,j}|$. Thus
$$f(X) = \sum_{j=1}^t \sum_{v \in V_{k,j}} L_v(X_{I_j}) \cdot R_v(X_{[n] \setminus I_j}),$$
where $L_v$ (resp. $R_v$) is the polynomial computed from source to $v$ (resp. from $v$ to sink).

**Step 1 (Choosing $Z$-rows $A$ so every cut $I_j$ stays balanced on $A$).** Fix any $2d$-subset $U \subseteq [n]$ (leaving $C = [n] \setminus U$ of size $c \le 3$). For each $j \in [t]$, set $I'_j := I_j \cap U$ and $k'_j := |I'_j|$; since $k - c \le k'_j \le k$, both $k'_j \ge m - 3$ and $2d - k'_j \ge m - 3$.

Draw $A \in \binom{U}{d}$ uniformly at random. Note that $A$ has the distribution of a uniform random subset $A_{\mathrm{bin}} \subseteq U$ (each element included independently with probability $1/2$) conditioned on $|A_{\mathrm{bin}}| = d$. By Lemma 4(1), $\Pr[|A_{\mathrm{bin}}| = d] = \frac{\binom{2d}{d}}{4^d} \ge \frac{1}{2\sqrt{d}}$. Under $A_{\mathrm{bin}}$, $|I'_j \cap A_{\mathrm{bin}}| \sim \mathrm{Bin}(k'_j, 1/2)$ and $|(U \setminus I'_j) \cap A_{\mathrm{bin}}| \sim \mathrm{Bin}(2d - k'_j, 1/2)$. Applying Lemma 4(3) to both:
$$\Pr\!\left[|I'_j \cap A_{\mathrm{bin}}| \le \frac{m - 3}{4}\right] \le \Pr\!\left[|I'_j \cap A_{\mathrm{bin}}| \le \frac{k'_j}{4}\right] < 2^{-k'_j / 6} \le 2^{-(m - 3)/6},$$
and identically $\Pr[|(U \setminus I'_j) \cap A_{\mathrm{bin}}| \le \frac{m-3}{4}] < 2^{-(m-3)/6}$. Conditioning on $|A_{\mathrm{bin}}| = d$ (where $|(U \setminus I'_j) \cap A| = d - |I'_j \cap A|$) gives
$$\Pr_{A \sim \mathrm{Unif}\binom{U}{d}}\!\left[\min\!\big(|I'_j \cap A|,\; d - |I'_j \cap A|\big) \le \frac{m - 3}{4}\right] < 2\sqrt{d} \cdot 2 \cdot 2^{-(m - 3)/6} = 4\sqrt{d}\cdot 2^{-(m-3)/6}.$$
By our hypothesis $4 t \sqrt{d} < 2^{(m-3)/6}$ and the union bound over $j \in [t]$, there exists $A \in \binom{U}{d}$ such that every $J_j := I_j \cap A = I'_j \cap A$ satisfies $\min(|J_j|, d - |J_j|) > \frac{m-3}{4}$. Since $\min(|J_j|, d - |J_j|)$ is an integer, $\min(|J_j|, d - |J_j|) \ge \lceil (m - 3)/4 \rceil = m' \ge 1$ (as $m \ge 7 \implies m - 3 \ge 4$), so in particular $1 \le |J_j| \le d - 1$ for all $j \in [t]$.

**Step 2 (Choosing a balanced word $w$ avoiding all $t$ cuts).** Apply the projection $X \mapsto M_A(Z, Y)$ of Lemma 1 (using $B := U \setminus A$ and $C := [n] \setminus U$) over $\mathbb{K} = \mathbb{F}(Y)$, obtaining $Q_A(Z, Y) := f(M_A(Z, Y)) \in \mathbb{K}_{\mathrm{sm}}[Z_1, \dots, Z_d]$ (identifying $A \cong [d]$):
$$Q_A(Z, Y) = \sum_{j=1}^t \sum_{v \in V_{k,j}} \widetilde{L}_v(Z_{J_j}) \cdot \widetilde{R}_v(Z_{[d] \setminus J_j}),$$
where $\widetilde{L}_v \in \mathbb{K}_{\mathrm{sm}}[Z_{J_j}]$ and $\widetilde{R}_v \in \mathbb{K}_{\mathrm{sm}}[Z_{[d] \setminus J_j}]$.

Draw $P \sim \mathrm{Unif}\binom{[d]}{d/2}$, defining a balanced word $w \in \{-1, +1\}^d$ ($w_{[d]} = 0$) by $w_a = +1$ iff $a \in P$. Put $\tau := \frac{\sqrt{m'}}{2t} - 1 > 0$. For each $j \in [t]$, $w_{J_j} = 2|P \cap J_j| - |J_j|$, so $|w_{J_j}| \le \tau$ holds iff $|P \cap J_j|$ lies in the interval $\big[\frac{|J_j| - \tau}{2}, \frac{|J_j| + \tau}{2}\big]$ of length $\tau$, which contains at most $\lfloor \tau \rfloor + 1 \le \tau + 1 = \frac{\sqrt{m'}}{2t}$ integers. By Lemma 4(4), each such integer value occurs with probability strictly less than $\frac{2}{\sqrt{m'}}$, whence
$$\Pr\big[|w_{J_j}| \le \tau\big] < (\tau + 1)\cdot \frac{2}{\sqrt{m'}} = \frac{1}{t}.$$
By the union bound over $j \in [t]$, there exists a balanced word $w \in \{-1, +1\}^d$ ($w_{[d]} = 0$) such that $|w_{J_j}| > \tau$ for all $j \in [t]$. For this $w$, since $w_{[d] \setminus J_j} = -w_{J_j}$, Lemma 0(2)–(3) and Lemma 1(2) yield
$$1 = \mathrm{rk}_w(Q_A) \le \sum_{j=1}^t \sum_{v \in V_{k,j}} 2^{-\frac{1}{2}(|w_{J_j}| + |w_{[d] \setminus J_j}|)} = \sum_{j=1}^t |V_{k,j}|\, 2^{-|w_{J_j}|} < W_k \cdot 2^{-\tau},$$
so $W_k > 2^\tau = \frac{1}{2}\cdot 2^{\frac{\sqrt{m'}}{2t}}$. $\blacksquare$

---

## 9. Proof of Proposition 3 (Single-Word Relative-Rank Barrier for Open Question 1)

We prove that the $n^{1/2-\varepsilon}$ type-width threshold of Theorem 2 cannot be pushed to $t = O(n)$ (Open Question 1: $f(n)$-narrow smABPs with $f(n) = O(n)$) using *any* single-word relative-rank measure $\mathrm{rk}_w$ (balanced or unbalanced, uniform or non-uniform variable-set sizes) applied at layer $k$.

### Proposition 3 (Cyclic-Interval Single-Word Relative-Rank Barrier)
1. Let $d \ge 4$, $k \in \{1, \dots, d - 1\}$, and $L \ge 0$. Let $I_j := \{j, j + 1, \dots, j + k - 1\} \bmod d$ ($j \in [d]$, representatives in $\{1, \dots, d\}$) be the $d$ cyclic intervals of length $k$. Then for **every** real weight vector $w = (w_1, \dots, w_d) \in [-L, +L]^d$, there exists $j^* \in [d]$ such that
   $$|w_{I_{j^*}}| + |w_{\overline{I_{j^*}}}| - |w_{[d]}| \le 2L.$$
   In particular, for set-multilinear polynomials over $X_1 \sqcup \dots \sqcup X_d$ with $|X_i| \le N = 2^L$, no single-word relative-rank measure $\mathrm{rk}_w$ (for any word $w \in [-L, +L]^d$ with $2^{|w_i|} \in [1, N]$) applied to a layer-$k$ multi-partition decomposition $f = \sum_{j=1}^d B_j$ ($\sum_j \operatorname{rank}_{I_j}(B_j) \le W_k$) can prove a lower bound exceeding $2^L = N$ on $W_k$.
2. Suppose further that $d = 2m$ with $m \ge 2$ even and $k = m$ (so there are only $m = d/2$ distinct unordered cyclic-interval bipartitions $\{I_j, \overline{I_j}\}$, $1 \le j \le m$). Over $\mathbb{L} := \mathbb{F}(Y, Y', z_1, \dots, z_m)$ and $X = X_1 \sqcup \dots \sqcup X_d$ with $|X_i| = 2$, the explicit polynomial
   $$H(X) := \sum_{j=1}^m z_j \cdot Q_{\mathrm{PER}, I_j}(X_{I_j}, Y) \cdot Q_{\mathrm{PER}, \overline{I_j}}(X_{\overline{I_j}}, Y')$$
   (where $Q_{\mathrm{PER}, S}$ is the degree-$m$ full-rank polynomial of Lemma 1 on variable sets $S$) has layer-$m$ multi-partition rank at most $m = d/2$ across the $m$ cyclic intervals $I_1, \dots, I_m$, yet satisfies $\mathrm{rk}_w(H) = 1$ (exact full rank $2^{d/2}$) for **every** balanced word $w \in \{-1, +1\}^d$ ($w_{[d]} = 0$).

*Proof.*
(1) Replacing $w$ by $-w$ leaves $|w_S|$ invariant for all $S$, so assume $B := w_{[d]} \ge 0$. Since every index $i \in [d]$ lies in exactly $k$ of the cyclic intervals $I_1, \dots, I_d$,
$$\frac{1}{d}\sum_{j=1}^d w_{I_j} = \frac{k}{d} B =: \mu \in [0, B].$$
Hence there exist indices $j_-, j_+ \in [d]$ with $w_{I_{j_-}} \le \mu \le w_{I_{j_+}}$. If $w_{I_{j_-}} = \mu$, take $j^* := j_-$; if $w_{I_{j_+}} = \mu$, take $j^* := j_+$. Otherwise $w_{I_{j_-}} < \mu < w_{I_{j_+}}$, and walking cyclically from $j_-$ to $j_+$ in unit steps $j \mapsto j + 1 \pmod d$, let $j$ be the last index with $w_{I_j} \le \mu$, so $w_{I_j} \le \mu < w_{I_{j+1}}$. Because $I_{j+1} = (I_j \setminus \{j\}) \cup \{j + k \bmod d\}$,
$$0 < w_{I_{j+1}} - w_{I_j} = w_{j+k} - w_j \le |w_{j+k}| + |w_j| \le 2L.$$
Therefore the endpoint $j^* \in \{j, j + 1\}$ closer to $\mu$ satisfies $|w_{I_{j^*}} - \mu| \le L$. Since $\mu \in [0, B]$, we have $x := w_{I_{j^*}} \in [-L, B + L]$. Examining the piecewise-linear function $\Delta(x) := |x| + |B - x| - B$ shows $\Delta(x) = 0$ for $x \in [0, B]$, $\Delta(x) = -2x \le 2L$ for $x \in [-L, 0)$, and $\Delta(x) = 2(x - B) \le 2L$ for $x \in (B, B + L]$. Thus $|w_{I_{j^*}}| + |w_{\overline{I_{j^*}}}| - |w_{[d]}| \le 2L$. For any target polynomial $f$, $\mathrm{rk}_w(f) \le 2^{-|w_{[d]}|/2}$, whereas a single rank-$1$ product across $(I_{j^*}, \overline{I_{j^*}})$ has relative-rank upper bound $2^{-\frac{1}{2}(|w_{I_{j^*}}| + |w_{\overline{I_{j^*}}}|)} \ge 2^{-L} \cdot 2^{-|w_{[d]}|/2}$, capping the ratio at $2^L = N$.

(2) Clearly $H$ is a sum of $m$ rank-$1$ products across the $m$ cuts $(I_1, \overline{I_1}), \dots, (I_m, \overline{I_m})$, so its multi-partition rank across $\{I_1, \dots, I_m\}$ is at most $m = d/2$. Fix any balanced word $w \in \{-1, +1\}^d$ ($w_{[d]} = 0$). Since $m = |I_j|$ is even, $w_{I_j} \equiv m \equiv 0 \pmod 2$ for every $j$, and $w_{I_{m+1}} = w_{\overline{I_1}} = -w_{I_1}$. As $j$ runs from $1$ to $m + 1$, each step changes $w_{I_j}$ by $w_{j+m} - w_j \in \{-2, 0, +2\}$; by discrete intermediate value, there exists $j^* \in \{1, \dots, m\}$ with $w_{I_{j^*}} = 0$ (and hence $w_{\overline{I_{j^*}}} = 0$). Specializing $z_{j^*} = 1$ and $z_j = 0$ for $j \ne j^*$ reduces $H$ to $Q_{\mathrm{PER}, I_{j^*}}(X_{I_{j^*}}, Y) \cdot Q_{\mathrm{PER}, \overline{I_{j^*}}}(X_{\overline{I_{j^*}}}, Y')$, which by Lemma 1(2) and Lemma 0(3) has relative rank $1 \cdot 1 = 1$. Since specialization cannot increase rank over $\mathbb{L}$, $\mathrm{rk}_w(H) = 1$. $\blacksquare$

*(Remark: In addition, the polynomial $G_{n,n} \in \mathsf{VBP}$ of Chatterjee–Kush–Saraf–Shpilka (`arXiv:2312.15874v3`, §2.5.2) is computable by a polynomial-size set-multilinear ABP whose vertices are even-size arcs $[L, R] \supseteq [1, 2]$ on the $n$-cycle, giving type width $\le n$ at every layer — hence $(n/2)$-narrow — which also rules out arc-full-rank measures against $O(n)$-narrow smABPs.)*

---

## 10. Mechanical Verification

The exact pure-stdlib verification script [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/arvind-1511.02308-narrow-smabp-per/verify.py) (imports restricted to `fractions`, `itertools`, `math`, `random`; zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`) passes `.venv/bin/python -B -W error -u targets/arvind-1511.02308-narrow-smabp-per/verify.py` (`ALL SUITES PASSED: PASS`, exit code `0`):
- **Suite 1 (Lemma 1):** Cross-checks the brute-force $n!$ definition of $\mathrm{PER}_n$ and $\mathrm{DET}_n$ on $M(Z, Y_0)$ for $n = 4, 5, 6$ ($c \in \{0, 1, 2\}$); verifies symbolic non-vanishing of $\det(\mathcal{M}_{P|N}(Q(Z, Y)))$ in $\mathbb{Z}[Y]$ and $\mathbb{F}_2[Y]$ for $d = 2$; verifies $\det(\mathcal{M}_{P|N}(Q(Z, Y_0))) \in \{-1, +1\}$ for all $6$ balanced partitions at $d = 4$ ($n = 8$) and all $20$ balanced partitions at $d = 6$ ($n = 12$); and exhibits explicit single-point witnesses $Y_1$ achieving simultaneous full rank $4$ across all $6$ balanced partitions of $d = 4$ over $\mathbb{Q}$, $\mathbb{F}_{17}$, and $\mathbb{F}_{2^4}$ (characteristic $2$).
- **Suite 2 (Lemma 2):** Exhaustively verifies laminar uniqueness over all binary trees on $d \in \{2, 3, 4, 5\}$ leaves ($1, 3, 15, 105$ trees), exact polynomial identity $C = \sum_i C_i$ on multi-proof-tree-type DAGs with shared gates and $+$-gate chains, and exact substitution collapse from a $6$-row UPT DAG to a $3$-row UPT DAG.
- **Suite 3 (Lemma 3):** Verifies all LCA-closure invariants ($|M^*| \le 2d/r$, $|\mathrm{ch}_{M^*}(u)| \le 2$, $|L_u| \le 2r - 2$, $4r|B| > d$) across $640$ balanced, caterpillar, and random binary trees up to $d = 64$, and verifies exact coefficient-by-coefficient polynomial equality of the DAG cluster factorization across $20$ non-trivial random DAGs with shared gates and $+$-gate chains.
- **Suite 4 (Lemma 4):** Verifies all central-binomial inequalities ($m \le 500$), exact Rademacher anti-concentration ($64 \le m \le 300$), exact $1$-line Chernoff tails ($b, K \le 150$), and exact Hypergeometric point-probability bounds (all even $4 \le d \le 60$, all $K, a$) in pure integer arithmetic.
- **Suite 5 (Theorems 1–2 & Corollaries 1a–1c):** Verifies exact rank-deficit bounds over $\mathbb{Q}$ and $\mathbb{F}_2$ for $d = 6$ and non-asymptotic integer feasibility of all parameter regimes.
- **Suite 6 (Proposition 3):** Verifies the cyclic-interval excess bound $\le 2L$ across $d \in \{4, 6, 8, 10, 12\}$ and all $k \in \{1, \dots, d-1\}$ with rational weights, exhaustively confirms exact-zero cyclic intervals for all balanced $w$ at $d = 4, 8$, and verifies an explicit rank-$2$ cyclic-interval witness $H$ achieving full rank $4$ across all $6$ balanced partitions of $d = 4$ over $\mathbb{Q}$ and $\mathbb{F}_{17}$.
