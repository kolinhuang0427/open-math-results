# Super-Polynomial Separation Between Classical Nondeterministic and Quantum Weakly Nondeterministic Communication Complexity

**Target:** `targets/legall-0511025-weak-nondet-cc`  
**Primary Source:** François Le Gall, *"Quantum Weakly Nondeterministic Communication Complexity"*, `arXiv:quant-ph/0511025` (Nov 2005; v3 Apr 2006) / *Proc. 31st MFCS 2006*, LNCS 4162, pp. 658–669 (`DOI:10.1007/11821069_57`) / *Theoret. Comput. Sci.* **486**:43–49, 2013 (`DOI:10.1016/j.tcs.2012.12.015`), §5 *"Discussion and Open Problems"*, lines 589–606 of `MFCS06quant-ph.tex`.

---

## Executive Summary & Scope Disclosure

Le Gall (2005/2006/2013) introduced **quantum weakly nondeterministic communication complexity** $Q_w(f)$ — the worst-case number of qubits exchanged by an **exact** (zero-error, probability-$1$) unentangled quantum communication protocol receiving a classical proof — and exhibited the first separation from classical nondeterministic communication complexity $N(f)$ for a total Boolean function, proving a **quadratic** gap $Q_w(\mathrm{HEQ}_{k, 2k}) = O(k)$ versus $N(\mathrm{HEQ}_{k, 2k}) = \Omega(k^2)$. In §5, Le Gall posed two open problems:

- **Main Open Problem (Goal A, `MFCS06quant-ph.tex` L602–606):** Whether a separation larger than quadratic exists between $N(f)$ and $Q_w(f)$ for a total Boolean function, asking whether an exponential gap is achievable or whether the largest achievable gap is polynomial (and possibly quadratic).
- **Sub-conjecture (Goal B, `MFCS06quant-ph.tex` L591–600):** Whether $N(\mathrm{HEQ}_{k, k'}) = \Omega(k k')$ holds for arbitrary $k' \ge 1$ (including $1 \ll k' \ll k$, where the Babai–Snevily–Wilson monomial bound fails).

### Main Results Proved Here

We **completely and unconditionally settle Goal A (the Main Open Problem)** in the affirmative, refuting both the quadratic and polynomial upper-bound speculations with an explicit family of total Boolean functions $f_d = \mathrm{GEQ}_{p(d), d, k'(d)}$ ($d \ge 2$):

1. **Theorem 1 (Stretched-Exponential Separation via Pure Padded Deutsch–Jozsa, No Grover):** For every integer $d \ge 2$, let $p = p(d)$ be the smallest prime with $p \ge 2d$, set $b := \lceil \log_2(p + 1) \rceil$, and set $k' := 2 d b$. Then the total Boolean function $f_d := \mathrm{GEQ}_{p, d, k'}$ on $n_d = k'(p+1)^d$-bit inputs satisfies:
   $$Q_w(f_d) \;\le\; \lceil \log_2(d + 1) \rceil + d b + 6(p + 1) d b \;=\; O\bigl(d^2 \log d\bigr),$$
   $$N(f_d) \;\ge\; d \cdot 2^d \log_2(p + 1) - 1 \;=\; \Omega\bigl(2^d \cdot d \log d\bigr).$$
   In particular, for every integer $d \ge 2$:
   $$N(f_d) \;>\; 2^{\,\frac{1}{9}\sqrt{\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}}}.$$
   Every quantum acceptance probability in this protocol is computed via a single round trip of padded Deutsch–Jozsa with exact rational inner products $1 - W(v)/p^r \in \{0, 1\}$.

2. **Theorem 2 (Tightened Exponent via Coherent Exact Amplitude Amplification & Proof-Length-Charged Exact `QCMA`):** Replacing the $(p + 1)$-child scan in the all-ones invalid case $w(v) = p + 1$ by a coherent exact-Grover search (with dummy-state angle tuning so acceptance/rejection probabilities are **exact** $1$ and $0$) reduces the quantum communication complexity to:
   $$Q_w(f_d) \;\le\; 48 d^{3/2} b \;=\; O\bigl(d^{3/2} \log d\bigr),$$
   yielding, for every integer $d \ge 2$:
   $$N(f_d) \;>\; 2^{\,\frac{1}{30}\left(\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}\right)^{2/3}}.$$
   Moreover, in both Theorem 1 and Theorem 2, the protocol uses **no prior entanglement**, gives a classical proof of length $O(d \log d)$ bits **only to Alice** (Bob receives no proof), and thus holds simultaneously in the private-proof model of Le Gall [LG05], the shared-proof model, and even the **proof-length-charged** exact `QCMA` communication model ($\mathrm{QCMA}_E^{\mathrm{cc}}(f_d) \le 52 d^{3/2} b$, giving $N(f_d) > 2^{\frac{1}{32}(\mathrm{QCMA}_E^{\mathrm{cc}}(f_d)/\log_2(\mathrm{QCMA}_E^{\mathrm{cc}}(f_d)+2))^{2/3}}$).

3. **Corollary 3 (Underlying Exact Quantum Query Separation):** The underlying total Boolean function $G_{p, d} : \{0, 1\}^{(p+1)^d} \to \{0, 1\}$ achieves classical $1$-certificate complexity $C^1(G_{p, d}) \ge C^1(G_{p, d}, \mathbf{0}) = 2^d$ versus quantum weakly nondeterministic query complexity $Q_w^{\mathrm{query}}(G_{p, d}) = O(\sqrt{d})$ (and proof-length-charged exact `QCMA` query complexity $O(d \log d)$).

### Transparent Scope Disclosure

- **Goal A (Main Open Problem, L602–606):** **Settled unconditionally** (super-polynomial / stretched-exponential separation $2^{\Omega((Q_w/\log Q_w)^{2/3})}$, disproving any polynomial or quadratic upper bound $N(f) \le \mathrm{poly}(Q_w(f))$ for total Boolean functions). *(Note: whether a full linear-in-exponent separation $N(f) = 2^{\Omega(Q_w(f))}$ is achievable remains open.)*
- **Goal B (Sub-conjecture on $\mathrm{HEQ}_{k, k'}$, L591–600):** **Remains open** in the intermediate regime $1 \ll k' \ll k$. Section 7 records brief structural remarks on $k' = 1$ (where coset partitioning gives $N(\mathrm{HEQ}_{k, 1}) \ge k$), monotonicity ($N(\mathrm{HEQ}_{k, k'}) \ge \max(k, \Omega(k'^2))$), and why $\mathbb{F}_2$-rank confirms Le Gall's obstruction.
- **Relation to prior literature:** Unlike de Wolf [dW03] (strong quantum nondeterminism `NQ`, where acceptance only needs probability $> 0$) and Sun–Villagra [SV13] (`ECCC TR13-110`, multiparty strong `NQP` vs `QCMA`), our separation compares classical $N(f)$ directly against **two-party exact weak nondeterminism** $Q_w(f)$ (and exact `QCMA` CC) on **total** Boolean functions.

---

## 1. Preliminaries and Exact Models

Let $[L] := \{1, 2, \dots, L\}$ for any positive integer $L$, and let $\mathbb{N} = \{0, 1, 2, \dots\}$. Following Le Gall [LG05, §2.1], we denote the **disagreement indicator** on any set $\Sigma$ by
$$\delta(a, b) := \begin{cases} 0 & \text{if } a = b, \\ 1 & \text{if } a \neq b, \end{cases} \qquad (a, b \in \Sigma).$$
*(Note: $\delta(a, b) = \mathbf{1}[a \neq b]$, so $\delta(a, a) = 0$.)*

### 1.1 Classical Nondeterministic Communication Complexity

Let $f : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be a total Boolean function. In a classical nondeterministic communication protocol [Hro97; LG05, §2.2.1], Alice receives input $x \in \mathcal{X}$ and a private classical proof string $z_A$, Bob receives input $y \in \mathcal{Y}$ and a private classical proof string $z_B$, and they communicate deterministically over a classical channel so that:
1. if $f(x, y) = 1$, there exist $(z_A, z_B)$ causing the protocol to output $1$;
2. if $f(x, y) = 0$, then for all $(z_A, z_B)$, the protocol outputs $0$.

The cost $N(f)$ is the minimum over all valid protocols of the worst-case number of bits exchanged over all inputs and proofs. A **rectangle** $R = A \times B \subseteq \mathcal{X} \times \mathcal{Y}$ is **$1$-monochromatic** for $f$ if $f(x, y) = 1$ for all $(x, y) \in R$. Let $C^1(f)$ denote the minimum number of $1$-monochromatic rectangles whose union equals $f^{-1}(1)$.

**Fact 1 ([Hro97; LG05, Fact 1]).** $N(f) = \lceil \log_2 C^1(f) \rceil$.

### 1.2 Quantum Weakly Nondeterministic Communication Complexity

In a **quantum weakly nondeterministic communication protocol** [LG05, Definition 2], Alice and Bob share **no prior entanglement**, receive inputs $x \in \mathcal{X}$, $y \in \mathcal{Y}$ and private classical proof strings $z_A, z_B$, have unlimited local unitary/measurement computation, and exchange qubits over a noiseless quantum channel so that:
1. if $f(x, y) = 1$, there exist $(z_A, z_B)$ such that the protocol outputs $1$ with probability $1$;
2. if $f(x, y) = 0$, then for **all** $(z_A, z_B)$, the protocol outputs $0$ with probability $1$.

The complexity $Q_w(f)$ is the minimum over all such protocols of the worst-case number of qubits exchanged over all inputs $(x, y)$ and all proofs $(z_A, z_B)$ (proof lengths are not charged). We also denote by $\mathrm{QCMA}_E^{\mathrm{cc}}(f)$ the **proof-length-charged** variant where the cost is the worst-case sum $|z_A| + |z_B| + (\text{qubits exchanged})$.

Every protocol we construct in Sections 3–4 ignores Bob's proof string ($|z_B| = 0$), uses no prior entanglement, and has an input-independent communication schedule (the worst-case qubit count is achieved uniformly over all inputs for each proof type). Hence our upper bounds apply identically in the private-proof model, the shared-proof model, and (adding $|z_A|$) to $\mathrm{QCMA}_E^{\mathrm{cc}}(f)$.

---

## 2. The Total Boolean Function Family $\mathrm{GEQ}_{p, d, k'}$

Fix integers $d \ge 1$, a prime $p \ge 2$, and an integer $k' \ge 1$. Set
$$L := p + 1, \qquad M := L^d = (p + 1)^d, \qquad \Sigma := \{0, 1, \dots, 2^{k'} - 1\}, \qquad q := |\Sigma| = 2^{k'}.$$

Consider the complete $L$-ary rooted tree $\mathcal{T}_{L, d}$ of height $d$. For each height $r \in \{0, 1, \dots, d\}$, index the $L^{d - r}$ nodes of height $r$ by tuples $v \in [L]^{d - r}$: the root at height $d$ is indexed by the empty tuple $\emptyset$, the leaves at height $0$ are indexed by $x \in [L]^d$, and each internal node $v \in [L]^{d - r}$ ($r \ge 1$) has the $L = p + 1$ children $(v, 1), (v, 2), \dots, (v, p + 1) \in [L]^{d - r + 1}$ at height $r - 1$.

### 2.1 Bottom-Up Tree Status

Given any binary leaf assignment $V = (V_x)_{x \in [L]^d} \in \{0, 1\}^{[L]^d}$, define a status $\mathrm{st}_V(v) \in \{\mathsf{0}, \mathsf{1}, \bot\}$ for every node $v$ of $\mathcal{T}_{L, d}$ inductively on the height $r = 0, 1, \dots, d$:

- **Base case ($r = 0$, leaf $x \in [L]^d$):**
  $$\mathrm{st}_V(x) := \begin{cases} \mathsf{0} & \text{if } V_x = 0, \\ \mathsf{1} & \text{if } V_x = 1. \end{cases}$$
- **Inductive step ($r \ge 1$, node $v \in [L]^{d - r}$):**
  - If $\mathrm{st}_V(v, j) = \bot$ for at least one $j \in [p + 1]$, set $\mathrm{st}_V(v) := \bot$.
  - Otherwise, all $p + 1$ children satisfy $\mathrm{st}_V(v, j) \in \{\mathsf{0}, \mathsf{1}\}$. Let
    $$w_V(v) := \bigl|\{j \in [p + 1] : \mathrm{st}_V(v, j) = \mathsf{1}\}\bigr| \in \{0, 1, \dots, p + 1\},$$
    and set
    $$\mathrm{st}_V(v) := \begin{cases} \mathsf{0} & \text{if } w_V(v) = 0, \\ \mathsf{1} & \text{if } w_V(v) = p, \\ \bot & \text{if } w_V(v) \in \{1, 2, \dots, p - 1, p + 1\}. \end{cases}$$

We call a node $v$ **valid** if $\mathrm{st}_V(v) \in \{\mathsf{0}, \mathsf{1}\}$, and **invalid** if $\mathrm{st}_V(v) = \bot$.

### 2.2 Definition of $G_{p, d}$ and $\mathrm{GEQ}_{p, d, k'}$

1. **Underlying total Boolean function $G_{p, d} : \{0, 1\}^{[L]^d} \to \{0, 1\}$:**
   $$G_{p, d}(V) := \begin{cases} 0 & \text{if } \mathrm{st}_V(\emptyset) = \mathsf{1}, \\ 1 & \text{if } \mathrm{st}_V(\emptyset) \in \{\mathsf{0}, \bot\}. \end{cases}$$
2. **Communication problem $\mathrm{GEQ}_{p, d, k'} : \Sigma^{[L]^d} \times \Sigma^{[L]^d} \to \{0, 1\}$:**
   - Alice receives $\mathbf{a} = (a_x)_{x \in [L]^d} \in \Sigma^{[L]^d}$ (input length $n = k' (p + 1)^d$ bits).
   - Bob receives $\mathbf{b} = (b_x)_{x \in [L]^d} \in \Sigma^{[L]^d}$ (input length $n = k' (p + 1)^d$ bits).
   - Define $V(\mathbf{a}, \mathbf{b}) \in \{0, 1\}^{[L]^d}$ by $V_x(\mathbf{a}, \mathbf{b}) := \delta(a_x, b_x) = \mathbf{1}[a_x \neq b_x]$, and output
     $$\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) := G_{p, d}\bigl(V(\mathbf{a}, \mathbf{b})\bigr).$$

Clearly $\mathrm{GEQ}_{p, d, k'}$ is a well-defined **total** Boolean function on $\Sigma^{[L]^d} \times \Sigma^{[L]^d}$. When $\mathbf{a} = \mathbf{b}$, we have $V_x(\mathbf{a}, \mathbf{a}) = 0$ for all $x$, so $\mathrm{st}_V(\emptyset) = \mathsf{0}$ and $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{a}) = 1$.

### 2.3 Exact Structural Properties of Valid and Invalid Trees

For any node $v \in [L]^{d - r}$ of height $r \in \{0, \dots, d\}$, let
$$W_V(v) := \sum_{y \in [L]^r} V_{(v, y)}$$
be the Hamming weight of the leaves in the subtree rooted at $v$.

**Lemma 1 (Exact Subtree Weight and Tree Dichotomy).** *For every $V \in \{0, 1\}^{[L]^d}$:*
1. *(Exact weight of valid subtrees)* For every height $r \in \{0, \dots, d\}$ and node $v \in [L]^{d - r}$:
   $$\mathrm{st}_V(v) = \mathsf{0} \implies W_V(v) = 0, \qquad \mathrm{st}_V(v) = \mathsf{1} \implies W_V(v) = p^r.$$
2. *(Hereditary validity)* If a node $v$ is valid, then every descendant of $v$ is valid. In particular, if $G_{p, d}(V) = 0$ (i.e., $\mathrm{st}_V(\emptyset) = \mathsf{1}$), then **every** node $v$ of $\mathcal{T}_{L, d}$ is valid, and every internal node $v$ satisfies $w_V(v) \in \{0, p\}$.
3. *(Witness existence on $1$-inputs)* $G_{p, d}(V) = 1$ holds if and only if **either**:
   - **(Zero root)** $\mathrm{st}_V(\emptyset) = \mathsf{0}$ (equivalently $V = \mathbf{0}$), **or**
   - **(Minimal invalid node)** there exist a height $r \in \{1, \dots, d\}$ and a node $v \in [L]^{d - r}$ such that all $p + 1$ children $(v, 1), \dots, (v, p + 1)$ are valid and $w_V(v) \in \{1, 2, \dots, p - 1, p + 1\}$.

*Proof.*
(1) By induction on $r$. For $r = 0$, $W_V(x) = V_x$, which is $0$ if $\mathrm{st}_V(x) = \mathsf{0}$ and $1 = p^0$ if $\mathrm{st}_V(x) = \mathsf{1}$. For $r \ge 1$, if $\mathrm{st}_V(v) = \mathsf{0}$, then all $p + 1$ children have status $\mathsf{0}$, so $W_V(v) = (p + 1) \cdot 0 = 0$; if $\mathrm{st}_V(v) = \mathsf{1}$, then exactly $p$ children have status $\mathsf{1}$ (each contributing $p^{r - 1}$) and one child has status $\mathsf{0}$ (contributing $0$), so $W_V(v) = p \cdot p^{r - 1} = p^r$.

(2) By definition, $\mathrm{st}_V(v) \neq \bot$ forces $\mathrm{st}_V(v, j) \neq \bot$ for all $j \in [p + 1]$ and $w_V(v) \in \{0, p\}$. Induction down the tree yields validity of all descendants.

(3) The backward direction is immediate from (2): if $G_{p, d}(V) = 0$, then $\mathrm{st}_V(\emptyset) = \mathsf{1} \neq \mathsf{0}$ and every internal node $v$ has $w_V(v) \in \{0, p\}$. For the forward direction, suppose $G_{p, d}(V) = 1$, so $\mathrm{st}_V(\emptyset) \in \{\mathsf{0}, \bot\}$. If $\mathrm{st}_V(\emptyset) = \mathsf{0}$, then the first case holds (and by (1), $W_V(\emptyset) = 0$, i.e., $V = \mathbf{0}$). Otherwise $\mathrm{st}_V(\emptyset) = \bot$. Since every leaf at height $0$ is valid, the set of heights $r \in \{1, \dots, d\}$ containing at least one invalid node is nonempty. Let $r^*$ be its minimum, and pick any invalid node $v^* \in [L]^{d - r^*}$ of height $r^*$. By minimality of $r^*$, all $p + 1$ children $(v^*, 1), \dots, (v^*, p + 1)$ (of height $r^* - 1$) are valid; since $\mathrm{st}_V(v^*) = \bot$, we must have $w_V(v^*) \in \{1, \dots, p - 1, p + 1\}$. $\square$

---

## 3. Quantum Upper Bound I: Pure Padded Deutsch–Jozsa Protocol

Throughout Sections 3 and 4, we assume $p \ge 2d$ (which guarantees that valid subtrees have relative weight strictly exceeding $1/2$ at every height $r \le d$).

### 3.1 Exact 1-Round-Trip Padded Deutsch–Jozsa Subroutine $\mathcal{T}_r(v)$

**Lemma 2 (Weight Threshold for $p \ge 2d$).** *If $d \ge 1$ and $p \ge 2d$, then for every $r \in \{1, \dots, d\}$:*
$$\frac{1}{2} \;<\; \frac{(p + 1)^r}{2 p^r} \;\le\; \frac{2d + 1}{2d + 2} \;<\; 1.$$

*Proof.* Since $p + 1 > p > 0$, we have $\frac{(p+1)^r}{2p^r} > \frac{1}{2}$ and $\frac{(p+1)^r}{2p^r} \le \frac{(p+1)^d}{2p^d}$. By Bernoulli's inequality $(1 - x)^d \ge 1 - d x$ for $x = \frac{1}{p+1} \in (0, 1)$,
$$\left(\frac{p}{p + 1}\right)^d = \left(1 - \frac{1}{p + 1}\right)^d \ge 1 - \frac{d}{p + 1} \ge 1 - \frac{d}{2d + 1} = \frac{d + 1}{2d + 1} > \frac{1}{2}.$$
Taking reciprocals and dividing by $2$ yields $\frac{(p+1)^d}{2p^d} \le \frac{2d+1}{2d+2} < 1$. $\square$

Fix any height $r \in \{1, \dots, d\}$ and any node $v \in [L]^{d - r}$ known classically to both Alice and Bob. Set
$$m_r := \bigl\lceil \log_2\bigl((p + 1)^r + 1\bigr) \bigr\rceil.$$
Identify $1 + (p + 1)^r$ distinct computational basis states of $\mathbb{C}^{2^{m_r}}$ with $|\mathrm{dum}\rangle$ and $\{|y\rangle : y \in [L]^r\}$ (for example, $|\mathrm{dum}\rangle = |0^{m_r}\rangle$ and $|y\rangle$ encoded injectively as the binary representations of $1, \dots, (p+1)^r$). Let
$$\beta_r := \sqrt{1 - \frac{(p + 1)^r}{2 p^r}} \in (0, 1), \qquad \alpha_r := \frac{1}{\sqrt{2 p^r}} > 0.$$
By Lemma 2, $\beta_r$ is strictly real and positive, and the vector
$$|\psi_r\rangle := \beta_r |\mathrm{dum}\rangle + \alpha_r \sum_{y \in [L]^r} |y\rangle \in \mathbb{C}^{2^{m_r}}$$
is a unit vector:
$$\|\,|\psi_r\rangle\,\|^2 = \beta_r^2 + (p + 1)^r \alpha_r^2 = \left(1 - \frac{(p + 1)^r}{2 p^r}\right) + \frac{(p + 1)^r}{2 p^r} = 1.$$

Define the diagonal phase unitary $O_v$ on $\mathbb{C}^{2^{m_r}}$ by
$$O_v |\mathrm{dum}\rangle := |\mathrm{dum}\rangle, \qquad O_v |y\rangle := (-1)^{V_{(v, y)}} |y\rangle \quad (y \in [L]^r),$$
and $O_v |z\rangle := |z\rangle$ on any unused basis state $|z\rangle \in \{0, 1\}^{m_r}$.

**Lemma 3 (Garbage-Free Phase Oracle Implementation & Exactness of $\mathcal{T}_r(v)$).** *Given $v \in [L]^{d - r}$ known classically to Alice and Bob ($1 \le r \le d$):*
1. *For any state $|\phi\rangle \in \mathbb{C}^{2^{m_r}}$ held by Alice, Alice and Bob can implement $|\phi\rangle \mapsto O_v |\phi\rangle$ exactly (leaving all ancillas in $|0^{k'}\rangle$ and using no prior entanglement) in a single round trip of $2(m_r + k')$ qubits.*
2. *Consider the subroutine $\mathcal{T}_r(v)$: Alice prepares $|\psi_r\rangle$, Alice and Bob apply $O_v$ once to produce $O_v |\psi_r\rangle$, and Alice performs the two-outcome projective measurement $\{|\psi_r\rangle\langle\psi_r|,\; I - |\psi_r\rangle\langle\psi_r|\}$, outputting $\mathsf{0}$ on outcome $|\psi_r\rangle\langle\psi_r|$ and $\mathsf{1}$ on outcome $I - |\psi_r\rangle\langle\psi_r|$. Then for every input $(\mathbf{a}, \mathbf{b})$:*
   $$\langle \psi_r | O_v | \psi_r \rangle = 1 - \frac{W_V(v)}{p^r}.$$
   *Consequently, if $\mathrm{st}_V(v) = \mathsf{0}$, then $\mathcal{T}_r(v)$ outputs $\mathsf{0}$ with probability $1$; if $\mathrm{st}_V(v) = \mathsf{1}$, then $\mathcal{T}_r(v)$ outputs $\mathsf{1}$ with probability $1$.*

*Proof.*
(1) Alice appends a $k'$-qubit ancilla $|0^{k'}\rangle$ to her $m_r$-qubit register and applies her local unitary $U_A^{(v)}$ defined on computational basis states by
$$U_A^{(v)} |y\rangle |s\rangle := |y\rangle |s \oplus a_{(v, y)}\rangle \quad (y \in [L]^r,\; s \in \{0, 1\}^{k'}),$$
and $U_A^{(v)} |z\rangle |s\rangle := |z\rangle |s\rangle$ for $|z\rangle \notin \{|y\rangle : y \in [L]^r\}$ (including $|\mathrm{dum}\rangle$), where $\oplus$ is bitwise XOR on $k'$-bit binary representations. She sends all $m_r + k'$ qubits to Bob. Bob applies his local diagonal unitary $U_B^{(v)}$ defined by
$$U_B^{(v)} |y\rangle |s\rangle := (-1)^{\delta(s, b_{(v, y)})} |y\rangle |s\rangle \quad (y \in [L]^r,\; s \in \{0, 1\}^{k'}),$$
and identity on all other $|z\rangle |s\rangle$, and sends all $m_r + k'$ qubits back to Alice. Finally, Alice applies $U_A^{(v)}$ a second time (since $(U_A^{(v)})^2 = I$). On every computational basis state $|y\rangle |0^{k'}\rangle$ ($y \in [L]^r$):
$$|y\rangle |0^{k'}\rangle \xrightarrow{U_A^{(v)}} |y\rangle |a_{(v, y)}\rangle \xrightarrow{U_B^{(v)}} (-1)^{\delta(a_{(v, y)}, b_{(v, y)})} |y\rangle |a_{(v, y)}\rangle \xrightarrow{U_A^{(v)}} (-1)^{V_{(v, y)}} |y\rangle |0^{k'}\rangle,$$
while on $|\mathrm{dum}\rangle |0^{k'}\rangle$ and every unused $|z\rangle |0^{k'}\rangle$ the state is unchanged. By linearity, $|\phi\rangle |0^{k'}\rangle \mapsto (O_v |\phi\rangle) |0^{k'}\rangle$ with the ancilla completely disentangled in $|0^{k'}\rangle$, using exactly $2(m_r + k')$ qubits.

(2) Using $(-1)^{V_{(v, y)}} = 1 - 2 V_{(v, y)}$ and $\beta_r^2 + (p+1)^r \alpha_r^2 = 1$, we compute directly:
$$\langle \psi_r | O_v | \psi_r \rangle = \beta_r^2 + \alpha_r^2 \sum_{y \in [L]^r} (1 - 2 V_{(v, y)}) = 1 - 2 \alpha_r^2 \sum_{y \in [L]^r} V_{(v, y)} = 1 - \frac{W_V(v)}{p^r}.$$
By Lemma 1(1), if $\mathrm{st}_V(v) = \mathsf{0}$ then $W_V(v) = 0$, so $|\langle \psi_r | O_v | \psi_r \rangle|^2 = 1$ (outputs $\mathsf{0}$ with probability $1$); if $\mathrm{st}_V(v) = \mathsf{1}$ then $W_V(v) = p^r$, so $|\langle \psi_r | O_v | \psi_r \rangle|^2 = 0$ (outputs $\mathsf{1}$ with probability $1$). $\square$

### 3.2 Pure Padded Deutsch–Jozsa Protocol for $\mathrm{GEQ}_{p, d, k'}$

**Theorem 3 (Pure Padded DJ Upper Bound).** *For all integers $d \ge 1$, primes $p \ge 2d$, and integers $k' \ge 1$, letting $b := \lceil \log_2(p + 1) \rceil$, there is a quantum weakly nondeterministic communication protocol (with no prior entanglement, classical proof given only to Alice of length at most $\lceil \log_2(d + 1) \rceil + d b$ bits) computing $\mathrm{GEQ}_{p, d, k'}$ with worst-case communication at most*
$$Q_w(\mathrm{GEQ}_{p, d, k'}) \;\le\; \lceil \log_2(d + 1) \rceil + d b + 2(p + 1)\bigl(d b + k'\bigr) \quad \text{qubits.}$$
*In particular, when $k' = 2 d b$,*
$$Q_w(\mathrm{GEQ}_{p, d, k'}) \;\le\; \lceil \log_2(d + 1) \rceil + d b + 6(p + 1) d b.$$

*Proof.* Set $L = p + 1 \le 2^b$. Note that for every $r \in \{1, \dots, d\}$, since $p \ge 2$ gives $b \ge 2$, we have $(p + 1)^r + 1 \le 2^{r b} + 1 \le 2^{r b + 1}$, so $m_r \le r b + 1$, and for $r \le d - 1$ we have $m_r \le (d - 1) b + 1 < d b$.

Alice's classical proof $z_A$ specifies an integer $r \in \{0, 1, \dots, d\}$ and, if $r \ge 1$, a node $v \in [L]^{d - r}$ (if $z_A$ is malformed, Alice immediately outputs $0$ without communicating). Bob ignores his proof string.

- **Case $r = 0$ (claiming $\mathrm{st}_V(\emptyset) = \mathsf{0}$):** Alice sends the tag $r = 0$ ($\lceil \log_2(d + 1) \rceil$ classical bits). Alice and Bob run $\mathcal{T}_d(\emptyset)$. Alice outputs $1$ if $\mathcal{T}_d(\emptyset)$ returns $\mathsf{0}$, and outputs $0$ if it returns $\mathsf{1}$.
  - *Communication:* $\lceil \log_2(d + 1) \rceil + 2(m_d + k') \le \lceil \log_2(d + 1) \rceil + 2(d b + 1 + k')$ qubits.
- **Case $r = 1$ (claiming leaf block $v \in [L]^{d - 1}$ has $w_V(v) \notin \{0, p\}$):** Alice sends $r = 1$ ($\lceil \log_2(d + 1) \rceil$ bits), $v$ ($(d - 1) b$ bits), and all $p + 1$ leaf values $a_{(v, 1)}, \dots, a_{(v, p + 1)}$ ($(p + 1) k'$ bits). Bob computes $w = \sum_{j=1}^{p+1} \delta(a_{(v, j)}, b_{(v, j)})$ and outputs $1$ if $w \notin \{0, p\}$ and $0$ otherwise.
  - *Communication:* $\lceil \log_2(d + 1) \rceil + (d - 1) b + (p + 1) k'$ classical bits.
- **Case $2 \le r \le d$ (claiming node $v \in [L]^{d - r}$ has all $p + 1$ children valid and $w_V(v) \notin \{0, p\}$):** Alice sends $r$ ($\lceil \log_2(d + 1) \rceil$ bits) and $v$ ($(d - r) b$ bits). For each $j = 1, 2, \dots, p + 1$ sequentially, Alice and Bob run $\mathcal{T}_{r - 1}(v, j)$ to obtain a bit $u_j \in \{0, 1\}$ ($0$ for $\mathsf{0}$, $1$ for $\mathsf{1}$). Alice computes $w = \sum_{j=1}^{p+1} u_j$ and outputs $1$ if $w \notin \{0, p\}$ and $0$ otherwise.
  - *Communication:* $\lceil \log_2(d + 1) \rceil + (d - r) b + 2(p + 1)(m_{r - 1} + k') \le \lceil \log_2(d + 1) \rceil + d b + 2(p + 1)(d b + k')$ qubits.

Checking $r = 0$ against the uniform bound: since $p \ge 2$ and $d b \ge 2$, we have $2(d b + 1 + k') \le d b + 2(p + 1)(d b + k')$. Thus every case uses at most $\lceil \log_2(d + 1) \rceil + d b + 2(p + 1)(d b + k')$ qubits (which equals $\lceil \log_2(d + 1) \rceil + d b + 6(p + 1) d b$ for $k' = 2 d b$).

**Completeness.** Suppose $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 1$. By Lemma 1(3):
- If $\mathrm{st}_V(\emptyset) = \mathsf{0}$, then under proof $r = 0$, Lemma 3(2) guarantees $\mathcal{T}_d(\emptyset)$ returns $\mathsf{0}$ with probability $1$, so Alice outputs $1$ with probability $1$.
- Otherwise, there exist $r^* \in \{1, \dots, d\}$ and $v^* \in [L]^{d - r^*}$ whose $p + 1$ children are all valid with $w_V(v^*) \in \{1, \dots, p - 1, p + 1\}$. Under proof $(r^*, v^*)$, if $r^* = 1$ Bob computes $w = w_V(v^*) \notin \{0, p\}$ deterministically and outputs $1$; if $r^* \ge 2$, Lemma 3(2) guarantees each $\mathcal{T}_{r^* - 1}(v^*, j)$ returns the exact status of $(v^*, j)$ with probability $1$, so $w = w_V(v^*) \notin \{0, p\}$ and Alice outputs $1$ with probability $1$.

**Soundness.** Suppose $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 0$, i.e., $\mathrm{st}_V(\emptyset) = \mathsf{1}$. By Lemma 1(2), every node of $\mathcal{T}_{L, d}$ is valid and every internal node $v$ satisfies $w_V(v) \in \{0, p\}$.
- Under proof $r = 0$, Lemma 3(2) guarantees $\mathcal{T}_d(\emptyset)$ returns $\mathsf{1}$ with probability $1$, so Alice outputs $0$ with probability $1$.
- Under any proof $(r, v)$ with $r \ge 1$, all $p + 1$ children of $v$ are valid. For $r = 1$, Bob deterministically computes $w = w_V(v) \in \{0, p\}$ and outputs $0$; for $r \ge 2$, Lemma 3(2) guarantees every $\mathcal{T}_{r - 1}(v, j)$ returns the exact status of $(v, j)$ with probability $1$, so $w = w_V(v) \in \{0, p\}$ and Alice outputs $0$ with probability $1$.

Hence the protocol is exact on every input. $\square$

---

## 4. Quantum Upper Bound II: Coherent Exact-Grover Refinement ($O(d^{3/2} \log d)$)

In Theorem 3, the factor $(p + 1)$ arose solely from evaluating all $p + 1$ children of an invalid node $v$. We now split invalid nodes $v$ into two subcases:
- **Subcase A ($w_V(v) \in \{1, \dots, p - 1\}$):** $v$ has at least one $\mathsf{1}$-child $j_1$ and at least two distinct $\mathsf{0}$-children $j_2 \neq j_3$. No valid node can have both a $\mathsf{1}$-child and two distinct $\mathsf{0}$-children (a $\mathsf{0}$-node has zero $\mathsf{1}$-children; a $\mathsf{1}$-node has only one $\mathsf{0}$-child). Thus checking only **three** children $(j_1, j_2, j_3)$ suffices, costing $O(d \log d)$ qubits.
- **Subcase B ($w_V(v) = p + 1$):** All $p + 1$ children of $v$ have status $\mathsf{1}$. We distinguish $w_V(v) = p + 1$ from $w_V(v) \in \{0, p\}$ in $O(\sqrt{p} \cdot (d \log p + k'))$ qubits using **exact dummy-padded amplitude amplification** (zero error, probability $1$) over a coherent phase oracle for the child statuses.

### 4.1 Exact Coherent Child-Status Oracle and Exact Dummy-Padded Grover

Fix $r \in \{1, \dots, d\}$ and a node $v \in [L]^{d - r}$ known classically to both players, assuming the promise that all $p + 1$ children $(v, 1), \dots, (v, p + 1)$ are valid with indicators $u_j := \mathbf{1}[\mathrm{st}_V(v, j) = \mathsf{1}] \in \{0, 1\}$.

Let $m_{\mathrm{out}} := \lceil \log_2(p + 2) \rceil$, and identify $p + 2$ orthonormal basis states of the outer Hilbert space $\mathcal{H}_{\mathrm{out}} := \mathbb{C}^{2^{m_{\mathrm{out}}}}$ with $|\mathrm{dum}_{\mathrm{out}}\rangle$ and $\{|j\rangle : j \in [p + 1]\}$. Define the ideal outer phase unitary $\widetilde{O}_v$ on $\mathcal{H}_{\mathrm{out}}$ by
$$\widetilde{O}_v |\mathrm{dum}_{\mathrm{out}}\rangle := |\mathrm{dum}_{\mathrm{out}}\rangle, \qquad \widetilde{O}_v |j\rangle := (-1)^{1 - u_j} |j\rangle \quad (j \in [p + 1]),$$
and identity on any unused basis states.

**Lemma 4 (Coherent Garbage-Free Implementation of $\widetilde{O}_v$).** *Suppose all $p + 1$ children of $v \in [L]^{d - r}$ are valid.*
1. *For $r = 1$, Alice and Bob implement $|\phi\rangle \mapsto \widetilde{O}_v |\phi\rangle$ exactly in $2(m_{\mathrm{out}} + k')$ qubits (one round trip).*
2. *For $r \ge 2$, let $\mathcal{H}_{\mathrm{in}} := \mathbb{C}^{2^{m_{r - 1}}}$ hold an ancilla initialized to $|\psi_{r - 1}\rangle$. Define the unitary $W_v$ on $\mathcal{H}_{\mathrm{out}} \otimes \mathcal{H}_{\mathrm{in}}$ by*
   $$W_v := \mathcal{O}_v \cdot \Bigl(\Pi_{\mathrm{act}} \otimes (I - 2|\psi_{r - 1}\rangle\langle\psi_{r - 1}|) + (I - \Pi_{\mathrm{act}}) \otimes I\Bigr) \cdot \mathcal{O}_v,$$
   *where $\Pi_{\mathrm{act}} := \sum_{j=1}^{p+1} |j\rangle\langle j|$ and $\mathcal{O}_v$ applies $O_{(v, j)}$ on $\mathcal{H}_{\mathrm{in}}$ controlled on $|j\rangle \in \mathcal{H}_{\mathrm{out}}$ ($j \in [p + 1]$) and acts as identity on $(I - \Pi_{\mathrm{act}}) \otimes \mathcal{H}_{\mathrm{in}}$. Then for every $|\phi\rangle \in \mathcal{H}_{\mathrm{out}}$,*
   $$W_v\bigl(|\phi\rangle \otimes |\psi_{r - 1}\rangle\bigr) \;=\; \bigl(\widetilde{O}_v |\phi\rangle\bigr) \otimes |\psi_{r - 1}\rangle,$$
   *and $W_v$ is implemented exactly (with no prior entanglement) in $4(m_{\mathrm{out}} + m_{r - 1} + k')$ qubits (two round trips).*

*Proof.*
(1) Identical to Lemma 3(1) with Bob's phase $(-1)^{1 - \delta(s, b_{(v, j)})}$ on $|j\rangle |s\rangle$ ($j \in [p + 1]$), leaving $|\mathrm{dum}_{\mathrm{out}}\rangle$ and unused states untouched.

(2) One call to $\mathcal{O}_v$ is implemented in one round trip of $2(m_{\mathrm{out}} + m_{r - 1} + k')$ qubits: Alice appends $|0^{k'}\rangle$, maps $|j\rangle |y\rangle |0^{k'}\rangle \mapsto |j\rangle |y\rangle |a_{(v, j, y)}\rangle$ for $j \in [p + 1], y \in [L]^{r - 1}$ (identity elsewhere), sends $m_{\mathrm{out}} + m_{r - 1} + k'$ qubits to Bob; Bob applies $(-1)^{\delta(s, b_{(v, j, y)})}$ on $|j\rangle |y\rangle |s\rangle$ and sends them back; Alice uncomputes $|a_{(v, j, y)}\rangle$. The middle reflection $\Pi_{\mathrm{act}} \otimes (I - 2|\psi_{r-1}\rangle\langle\psi_{r-1}|) + (I - \Pi_{\mathrm{act}}) \otimes I$ is local to Alice (0 qubits). Thus $W_v$ uses two calls to $\mathcal{O}_v$, costing $4(m_{\mathrm{out}} + m_{r - 1} + k')$ qubits.

To check the action of $W_v$ on $|\phi\rangle \otimes |\psi_{r-1}\rangle$, verify it on every basis state of $\mathcal{H}_{\mathrm{out}}$:
- On $|z\rangle \otimes |\psi_{r-1}\rangle$ with $|z\rangle \in \operatorname{im}(I - \Pi_{\mathrm{act}})$ (including $|\mathrm{dum}_{\mathrm{out}}\rangle$): all three factors act as identity, yielding $|z\rangle \otimes |\psi_{r-1}\rangle = (\widetilde{O}_v |z\rangle) \otimes |\psi_{r-1}\rangle$.
- On $|j\rangle \otimes |\psi_{r-1}\rangle$ with $u_j = 0$ ($\mathrm{st}_V(v, j) = \mathsf{0}$): by Lemma 1(1), $V_{(v, j, y)} = 0$ for all $y \in [L]^{r - 1}$, so $O_{(v, j)} |\psi_{r-1}\rangle = |\psi_{r-1}\rangle$. The middle gate sends $|\psi_{r-1}\rangle \mapsto -|\psi_{r-1}\rangle$, and the second $\mathcal{O}_v$ leaves $-|\psi_{r-1}\rangle$ fixed, yielding $-|j\rangle \otimes |\psi_{r-1}\rangle = (-1)^{1 - 0} |j\rangle \otimes |\psi_{r-1}\rangle$.
- On $|j\rangle \otimes |\psi_{r-1}\rangle$ with $u_j = 1$ ($\mathrm{st}_V(v, j) = \mathsf{1}$): by Lemma 3(2), $\langle \psi_{r-1} | O_{(v, j)} | \psi_{r-1} \rangle = 1 - p^{r-1}/p^{r-1} = 0$, so $O_{(v, j)} |\psi_{r-1}\rangle \perp |\psi_{r-1}\rangle$. Hence the middle gate $(I - 2|\psi_{r-1}\rangle\langle\psi_{r-1}|)$ acts as $+1$ on $O_{(v, j)} |\psi_{r-1}\rangle$, and the second $\mathcal{O}_v$ applies $O_{(v, j)}^2 = I$, yielding $+|j\rangle \otimes |\psi_{r-1}\rangle = (-1)^{1 - 1} |j\rangle \otimes |\psi_{r-1}\rangle$.

By linearity, $W_v(|\phi\rangle \otimes |\psi_{r-1}\rangle) = (\widetilde{O}_v |\phi\rangle) \otimes |\psi_{r-1}\rangle$, with the inner register completely disentangled in $|\psi_{r-1}\rangle$. $\square$

**Lemma 5 (Exact Dummy-Padded Grover for $w_V(v) = p + 1$ vs $w_V(v) = p$).** *Set*
$$T_p := \left\lceil \frac{\pi}{4 \arcsin(1 / \sqrt{p + 1})} \right\rceil, \qquad \theta^* := \frac{\pi}{4 T_p}, \qquad \lambda_p := \sqrt{(p + 1) \sin^2(\theta^*)}, \qquad \mu_p := \sqrt{1 - \lambda_p^2}.$$
*Then:*
1. *$\lambda_p \in (0, 1]$ and $\mu_p \in [0, 1)$ are real, so $|\Phi_0\rangle := \mu_p |\mathrm{dum}_{\mathrm{out}}\rangle + \frac{\lambda_p}{\sqrt{p + 1}} \sum_{j=1}^{p + 1} |j\rangle \in \mathcal{H}_{\mathrm{out}}$ is a unit vector.*
2. *Define $U_{\Phi_0} := 2|\Phi_0\rangle\langle\Phi_0| - I$ (local to Alice) and $G_v := U_{\Phi_0} \widetilde{O}_v$. Suppose all $p + 1$ children of $v$ are valid. After preparing $|\Phi_0\rangle$ (and $|\psi_{r-1}\rangle$ if $r \ge 2$), applying $G_v$ exactly $T_p$ times (via Lemma 4), and measuring $\mathcal{H}_{\mathrm{out}}$ with $\{|\Phi_0\rangle\langle\Phi_0|,\; I - |\Phi_0\rangle\langle\Phi_0|\}$:*
   - *if $w_V(v) = p + 1$, outcome $|\Phi_0\rangle\langle\Phi_0|$ occurs with **exact probability $1$**;*
   - *if $w_V(v) = p$, outcome $|\Phi_0\rangle\langle\Phi_0|$ occurs with **exact probability $0$**.*
3. *For every prime $p \ge 2$, $T_p \le \sqrt{p + 1} + 1$.*

*Proof.*
(1) Since $T_p \ge \frac{\pi}{4 \arcsin(1/\sqrt{p+1})}$, we have $0 < \theta^* \le \arcsin(1/\sqrt{p+1}) \le \pi/4$. Since $\sin$ is strictly increasing on $[0, \pi/2]$, $0 < \sin(\theta^*) \le 1/\sqrt{p + 1}$, so $0 < \lambda_p^2 = (p + 1)\sin^2(\theta^*) \le 1$ and $\mu_p^2 = 1 - \lambda_p^2 \in [0, 1)$. Moreover $\|\,|\Phi_0\rangle\,\|^2 = \mu_p^2 + (p+1)\frac{\lambda_p^2}{p+1} = 1$.

(2) By Lemma 4, each iteration implements $G_v$ cleanly on $\mathcal{H}_{\mathrm{out}}$ while leaving $|\psi_{r-1}\rangle$ disentangled.
- If $w_V(v) = p + 1$, then $u_j = 1$ for all $j \in [p + 1]$, so $\widetilde{O}_v$ acts as identity on $\operatorname{span}\{|\mathrm{dum}_{\mathrm{out}}\rangle, |1\rangle, \dots, |p+1\rangle\}$. Since $U_{\Phi_0}|\Phi_0\rangle = |\Phi_0\rangle$, we obtain $G_v^{T_p}|\Phi_0\rangle = |\Phi_0\rangle$, so $|\langle \Phi_0 | G_v^{T_p} | \Phi_0 \rangle|^2 = 1$.
- If $w_V(v) = p$, then there is a unique index $j^* \in [p + 1]$ with $u_{j^*} = 0$, while $u_j = 1$ for all $j \neq j^*$. Decompose
  $$|\Phi_0\rangle = \cos\theta^* |e_0\rangle + \sin\theta^* |e_1\rangle,$$
  where $|e_1\rangle := |j^*\rangle$ (with $\langle e_1 | \Phi_0 \rangle = \frac{\lambda_p}{\sqrt{p+1}} = \sin\theta^*$) and
  $$|e_0\rangle := \frac{1}{\cos\theta^*}\left(\mu_p |\mathrm{dum}_{\mathrm{out}}\rangle + \frac{\lambda_p}{\sqrt{p + 1}} \sum_{\substack{j \in [p + 1] \\ j \neq j^*}} |j\rangle\right).$$
  Note that $\langle e_0 | e_1 \rangle = 0$ and $\|\,|e_0\rangle\,\|^2 = \frac{1}{\cos^2\theta^*}(\mu_p^2 + p \frac{\lambda_p^2}{p+1}) = \frac{1 - \lambda_p^2/(p+1)}{\cos^2\theta^*} = \frac{1 - \sin^2\theta^*}{\cos^2\theta^*} = 1$. In the invariant $2$-dimensional orthonormal basis $(|e_0\rangle, |e_1\rangle)$, $\widetilde{O}_v$ fixes $|e_0\rangle$ and negates $|e_1\rangle$, while $U_{\Phi_0} = 2|\Phi_0\rangle\langle\Phi_0| - I$:
  $$\widetilde{O}_v = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \quad U_{\Phi_0} = \begin{pmatrix} \cos 2\theta^* & \sin 2\theta^* \\ \sin 2\theta^* & -\cos 2\theta^* \end{pmatrix}, \quad G_v = U_{\Phi_0} \widetilde{O}_v = \begin{pmatrix} \cos 2\theta^* & -\sin 2\theta^* \\ \sin 2\theta^* & \cos 2\theta^* \end{pmatrix}.$$
  Hence $G_v$ is a rotation by $+2\theta^*$, so by induction on $t \ge 0$,
  $$G_v^t |\Phi_0\rangle = \cos\bigl((2t + 1)\theta^*\bigr) |e_0\rangle + \sin\bigl((2t + 1)\theta^*\bigr) |e_1\rangle.$$
  At $t = T_p$,
  $$\langle \Phi_0 | G_v^{T_p} | \Phi_0 \rangle = \cos\theta^* \cos\bigl((2 T_p + 1)\theta^*\bigr) + \sin\theta^* \sin\bigl((2 T_p + 1)\theta^*\bigr) = \cos(2 T_p \theta^*) = \cos\left(\frac{\pi}{2}\right) = 0,$$
  so $|\langle \Phi_0 | G_v^{T_p} | \Phi_0 \rangle|^2 = 0$.

(3) Since $\arcsin(x) > x$ for all $x \in (0, 1)$ and $\frac{\pi}{4} < 1$, we have $\frac{\pi}{4 \arcsin(1/\sqrt{p+1})} < \frac{\pi}{4}\sqrt{p + 1} < \sqrt{p + 1}$, whence $T_p \le \sqrt{p + 1} + 1$. $\square$

### 4.2 Refined Protocol for $\mathrm{GEQ}_{p, d, k'}$

**Theorem 4 (Coherent Exact-Grover Upper Bound).** *For every integer $d \ge 2$, prime $p \in [2d, 4d]$, $b := \lceil \log_2(p + 1) \rceil$, and $k' := 2 d b$, there is a quantum weakly nondeterministic communication protocol (with no prior entanglement, and classical proof of length at most $4 d b$ bits given only to Alice) computing $\mathrm{GEQ}_{p, d, k'}$ with:*
$$Q_w(\mathrm{GEQ}_{p, d, k'}) \;\le\; 48 d^{3/2} b, \qquad \mathrm{QCMA}_E^{\mathrm{cc}}(\mathrm{GEQ}_{p, d, k'}) \;\le\; 52 d^{3/2} b.$$

*Proof.* Note that $d \ge 2$ and $p \ge 4$ give $p \ge 5$ (smallest prime $\ge 4$), so $b = \lceil \log_2(p + 1) \rceil \ge 3$ and $m_{\mathrm{out}} = \lceil \log_2(p + 2) \rceil \le b + 1$. Also $p + 1 \le 4d + 1 \le 5d$, so by Lemma 5(3), $T_p \le \sqrt{5d} + 1 \le 3\sqrt{d}$ (since $\sqrt{5} + 1/\sqrt{2} < 2.95 < 3$).

Alice's classical proof $z_A$ selects one of $2d + 1$ modes — `0`, `(r, A)`, or `(r, B)` for $r \in \{1, \dots, d\}$ — encoded in $\lceil \log_2(2d + 1) \rceil$ bits, together with node/child indices (malformed proofs cause Alice to output $0$ immediately):

- **Mode `0`:** Identical to Case $r = 0$ of Theorem 3. Communication: $\lceil \log_2(2d + 1) \rceil + 2(m_d + k') \le d b + 6 d b + 2 = 7 d b + 2$ qubits.
- **Mode `(r, A)` ($1 \le r \le d$, claiming $v \in [L]^{d - r}$ has $w_V(v) \in \{1, \dots, p - 1\}$ with witness $(v, j_1, j_2, j_3)$, $j_2 \neq j_3$):** Alice checks locally that $j_2 \neq j_3$ (else outputs $0$), then sends the mode, $v$, and $(j_1, j_2, j_3)$ ($\lceil \log_2(2d + 1) \rceil + (d - r + 3) b$ bits). Alice and Bob evaluate the three children $(v, j_1), (v, j_2), (v, j_3)$ (via $3 k'$ bits if $r = 1$, or three calls to $\mathcal{T}_{r-1}$ if $r \ge 2$, obtaining $u_{j_1}, u_{j_2}, u_{j_3} \in \{0, 1\}$), and output $1$ iff $u_{j_1} = 1 \land u_{j_2} = 0 \land u_{j_3} = 0$.
  - *Communication:* at most $\lceil \log_2(2d + 1) \rceil + (d + 2) b + 3 \cdot 2(d b + 2 d b) \le d b + 2 d b + 18 d b = 21 d b$ qubits (using $\lceil \log_2(2d + 1) \rceil \le d b$ and $(d + 2) b \le 2 d b$ for $d \ge 2$).
- **Mode `(r, B)` ($1 \le r \le d$, claiming $v \in [L]^{d - r}$ has $w_V(v) = p + 1$):** Alice sends the mode and $v$ ($\lceil \log_2(2d + 1) \rceil + (d - r) b$ bits).
  - **Step A:** Alice and Bob evaluate child $(v, 1)$ (if $r = 1$, Alice sends $a_{(v, 1)}$ and Bob returns $\delta(a_{(v, 1)}, b_{(v, 1)})$ in $k' + 1$ bits; if $r \ge 2$, they run $\mathcal{T}_{r-1}(v, 1)$ in $2(m_{r-1} + k') \le 6 d b$ qubits), yielding a bit $c_A \in \{0, 1\}$.
  - **Step B:** Alice and Bob run the exact dummy-padded Grover procedure of Lemma 5 for $T_p$ iterations on node $v$, yielding $c_B = 1$ on outcome $|\Phi_0\rangle\langle\Phi_0|$ and $c_B = 0$ otherwise.
  - Alice outputs $c_A \land c_B$.
  - *Communication:* Each call to $\widetilde{O}_v$ costs at most $2(m_{\mathrm{out}} + k') \le 6 d b$ qubits for $r = 1$, and by Lemma 4(2) at most $4(m_{\mathrm{out}} + m_{r - 1} + k') \le 4\bigl((b + 1) + ((r - 1)b + 1) + 2 d b\bigr) \le 4(3 d b + 2) = 12 d b + 8 \le 14 d b$ qubits for $r \ge 2$ (since $d b \ge 6 \implies 8 < 2 d b$). Thus Mode `(r, B)` uses at most
    $$d b + d b + 6 d b + T_p \cdot 14 d b \;\le\; 8 d b + 42 d^{3/2} b \;\le\; 48 d^{3/2} b \quad \text{qubits}$$
    (since $6\sqrt{2} > 8$ gives $8 d \le 6 d^{3/2}$ for all $d \ge 2$).

Since $7 d b + 2 < 21 d b < 48 d^{3/2} b$ for all $d \ge 2$, the worst-case quantum communication over all modes is at most $48 d^{3/2} b$ qubits. Alice's classical proof length is at most $\lceil \log_2(2d + 1) \rceil + (d + 3) b \le 4 d b$ bits, so $\mathrm{QCMA}_E^{\mathrm{cc}}(\mathrm{GEQ}_{p, d, k'}) \le 48 d^{3/2} b + 4 d b \le 52 d^{3/2} b$.

**Completeness.** Let $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 1$. By Lemma 1(3):
- If $\mathrm{st}_V(\emptyset) = \mathsf{0}$, Mode `0` outputs $1$ with probability $1$.
- Otherwise, let $(r^*, v^*)$ be a minimal invalid node, so all $p + 1$ children of $v^*$ are valid and $w_V(v^*) \in \{1, \dots, p - 1, p + 1\}$.
  - If $1 \le w_V(v^*) \le p - 1$, then $v^*$ has at least $1$ child with status $\mathsf{1}$ (pick $j_1$) and at least $(p + 1) - (p - 1) = 2$ children with status $\mathsf{0}$ (pick distinct $j_2 \neq j_3$). Mode `(r^*, A)` with witness $(v^*, j_1, j_2, j_3)$ evaluates all three valid children exactly by Lemma 3(2) (or directly for $r^* = 1$) and outputs $1$ with probability $1$.
  - If $w_V(v^*) = p + 1$, then all $p + 1$ children of $v^*$ have status $\mathsf{1}$. In Mode `(r^*, B)` with witness $v^*$, Step A evaluates child $(v^*, 1)$ and returns $c_A = 1$ with probability $1$, and Step B returns $c_B = 1$ with probability $1$ by Lemma 5(2), so Alice outputs $1$ with probability $1$.

**Soundness.** Let $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 0$, so $\mathrm{st}_V(\emptyset) = \mathsf{1}$. By Lemma 1(2), every node in $\mathcal{T}_{L, d}$ is valid and every internal node $v$ satisfies $w_V(v) \in \{0, p\}$.
- Mode `0` outputs $0$ with probability $1$ by Lemma 3(2).
- Under any Mode `(r, A)` proof $(v, j_1, j_2, j_3)$ with $j_2 \neq j_3$, all three children are valid and evaluated exactly; since $w_V(v) = 0$ forbids $u_{j_1} = 1$ while $w_V(v) = p$ forbids two distinct children $j_2 \neq j_3$ from both having $u = 0$, the output is $0$ with probability $1$.
- Under any Mode `(r, B)` proof $v$, all $p + 1$ children of $v$ are valid with $w_V(v) \in \{0, p\}$:
  - if $w_V(v) = 0$, child $(v, 1)$ has status $\mathsf{0}$, so Step A returns $c_A = 0$ with probability $1$, forcing $c_A \land c_B = 0$ with probability $1$;
  - if $w_V(v) = p$, Lemma 5(2) guarantees Step B returns $c_B = 0$ with probability $1$, forcing $c_A \land c_B = 0$ with probability $1$.

Thus the protocol is exact on every input. $\square$

---

## 5. Classical Lower Bound: Telescoping Mod-$p$ Polynomial Method

We now prove an exponential-in-$d$ lower bound on $N(\mathrm{GEQ}_{p, d, k'})$ via a telescoping mod-$p$ generalization of the Babai–Snevily–Wilson [BSW95] / Le Gall [LG05, §4] polynomial method.

### 5.1 Diagonal Rectangle Size Bound

**Theorem 5 (Avoiding-Set Upper Bound).** *Let $d \ge 1$, let $p \ge 2$ be a prime, let $k' \ge 1$, and set $L := p + 1$, $M := L^d$, $D := 2^d$, $\Sigma := \{0, \dots, 2^{k'} - 1\}$, and $q := 2^{k'}$. Suppose $A \subseteq \Sigma^{[L]^d}$ is a subset such that $A \times A$ is $1$-monochromatic for $\mathrm{GEQ}_{p, d, k'}$ (i.e., $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 1$ for all $\mathbf{a}, \mathbf{b} \in A$). Then:*
$$|A| \;\le\; \sum_{i=0}^{M - D} (q - 1)^i \binom{M}{i}.$$

*Proof.* For each $a \in \Sigma$, define the univariate rational polynomial
$$\varepsilon_a(X) := 1 - \prod_{\substack{t \in \Sigma \\ t \neq a}} \frac{X - t}{a - t} \in \mathbb{Q}[X].$$
Then $\varepsilon_a(b) = \delta(a, b) = \mathbf{1}[a \neq b]$ for every $b \in \Sigma$.

Let $\mathbf{X} = (X_x)_{x \in [L]^d}$ be a tuple of $M$ indeterminates. Fix any $\mathbf{a} \in \Sigma^{[L]^d}$. For every height $r \in \{0, 1, \dots, d\}$ and every node $v \in [L]^{d - r}$, define the polynomial $U^{(r)}_{\mathbf{a}, v}(\mathbf{X}) \in \mathbb{Q}[\mathbf{X}]$ by
$$U^{(r)}_{\mathbf{a}, v}(\mathbf{X}) := 1 - \prod_{(s_1, \dots, s_r) \in \{1, 2\}^r} \Bigl(1 - \varepsilon_{a_{(v, s_1, \dots, s_r)}}\bigl(X_{(v, s_1, \dots, s_r)}\bigr)\Bigr),$$
with the convention for $r = 0$ (empty tuple) that $U^{(0)}_{\mathbf{a}, x}(\mathbf{X}) := \varepsilon_{a_x}(X_x)$.

**Claim 5.1 (Properties of $U^{(r)}_{\mathbf{a}, v}$).** *For every $\mathbf{a}, \mathbf{b} \in \Sigma^{[L]^d}$, $r \in \{0, \dots, d\}$, and $v \in [L]^{d - r}$ (writing $V := V(\mathbf{a}, \mathbf{b})$):*
1. $U^{(r)}_{\mathbf{a}, v}(\mathbf{X})$ *depends only on the $2^r$ variables $\{X_{(v, s_1, \dots, s_r)} : (s_1, \dots, s_r) \in \{1, 2\}^r\}$.*
2. $U^{(r)}_{\mathbf{a}, v}(\mathbf{b}) \in \{0, 1\} \subset \mathbb{Z}$ *(even when $v$ is invalid).*
3. *Whenever $v$ is valid ($\mathrm{st}_V(v) \in \{\mathsf{0}, \mathsf{1}\}$), $U^{(r)}_{\mathbf{a}, v}(\mathbf{b}) = \mathbf{1}[\mathrm{st}_V(v) = \mathsf{1}]$.*

*Proof of Claim 5.1.* (1) is immediate from the definition. (2) holds because every $\varepsilon_{a_x}(b_x) = \delta(a_x, b_x) \in \{0, 1\}$, so every factor $1 - \varepsilon \in \{0, 1\}$ and their product lies in $\{0, 1\}$. We prove (3) by induction on $r$:
- *Base $r = 0$:* $U^{(0)}_{\mathbf{a}, x}(\mathbf{b}) = \delta(a_x, b_x) = V_x = \mathbf{1}[\mathrm{st}_V(x) = \mathsf{1}]$.
- *Inductive step $r \ge 1$:*
  - If $\mathrm{st}_V(v) = \mathsf{0}$, then by Lemma 1(1), $V_{(v, y)} = 0$ for all $y \in [L]^r$, so every factor $1 - \delta = 1$ and $U^{(r)}_{\mathbf{a}, v}(\mathbf{b}) = 1 - 1 = 0$.
  - If $\mathrm{st}_V(v) = \mathsf{1}$, then among its $p + 1$ children $(v, 1), \dots, (v, p + 1)$, exactly $p$ have status $\mathsf{1}$ and only $1$ has status $\mathsf{0}$. Hence at least one of the two children $(v, 1), (v, 2)$ has status $\mathsf{1}$; choose $s_1^* \in \{1, 2\}$ with $\mathrm{st}_V(v, s_1^*) = \mathsf{1}$. By the induction hypothesis on $(v, s_1^*)$ (height $r - 1$), $U^{(r - 1)}_{\mathbf{a}, (v, s_1^*)}(\mathbf{b}) = 1$, which means there exists $(s_2^*, \dots, s_r^*) \in \{1, 2\}^{r - 1}$ such that $\varepsilon_{a_{(v, s_1^*, \dots, s_r^*)}}(b_{(v, s_1^*, \dots, s_r^*)}) = 1$. That factor in the product defining $U^{(r)}_{\mathbf{a}, v}(\mathbf{b})$ vanishes, so the product is $0$ and $U^{(r)}_{\mathbf{a}, v}(\mathbf{b}) = 1 - 0 = 1$. $\square_{\text{Claim}}$

Now define, for each $\mathbf{a} \in \Sigma^{[L]^d}$, the multivariate polynomial
$$F_{\mathbf{a}}(\mathbf{X}) := \prod_{r=1}^{d} \;\prod_{v \in [L]^{d - r}} \;\prod_{c=1}^{p - 1} \Biggl(c - \sum_{j=1}^{p + 1} U^{(r - 1)}_{\mathbf{a}, (v, j)}(\mathbf{X})\Biggr) \in \mathbb{Q}[\mathbf{X}].$$

**Claim 5.2 (Mod-$p$ Diagonal Orthogonality on $A$).** *For all $\mathbf{a}, \mathbf{b} \in A$, $F_{\mathbf{a}}(\mathbf{b}) \in \mathbb{Z}$, and:*
$$F_{\mathbf{a}}(\mathbf{b}) \;\equiv\; \begin{cases} \text{a nonzero residue} \pmod p & \text{if } \mathbf{a} = \mathbf{b}, \\ 0 \pmod p & \text{if } \mathbf{a} \neq \mathbf{b}. \end{cases}$$

*Proof of Claim 5.2.* By Claim 5.1(2), every $U^{(r-1)}_{\mathbf{a}, (v, j)}(\mathbf{b}) \in \{0, 1\}$, so every factor $c - \sum_{j=1}^{p+1} U^{(r-1)}_{\mathbf{a}, (v, j)}(\mathbf{b})$ is an integer, hence $F_{\mathbf{a}}(\mathbf{b}) \in \mathbb{Z}$.
- If $\mathbf{a} = \mathbf{b}$, then $V(\mathbf{a}, \mathbf{a}) = \mathbf{0}$, so every $U^{(r-1)}_{\mathbf{a}, (v, j)}(\mathbf{a}) = 0$. Therefore
  $$F_{\mathbf{a}}(\mathbf{a}) = \prod_{r=1}^{d} \prod_{v \in [L]^{d - r}} \prod_{c=1}^{p - 1} c = \bigl((p - 1)!\bigr)^{\sum_{r=1}^{d} (p + 1)^{d - r}}.$$
  Since $p$ is prime, $p \nmid c$ for every $c \in \{1, \dots, p - 1\}$, so $p \nmid F_{\mathbf{a}}(\mathbf{a})$ (in fact, by Wilson's theorem $(p - 1)! \equiv -1 \pmod p$, so $F_{\mathbf{a}}(\mathbf{a}) \equiv \pm 1 \pmod p$).
- If $\mathbf{a} \neq \mathbf{b}$ with $\mathbf{a}, \mathbf{b} \in A$, then $V := V(\mathbf{a}, \mathbf{b}) \neq \mathbf{0}$ (so $\mathrm{st}_V(\emptyset) \neq \mathsf{0}$ by Lemma 1(1)) while $G_{p, d}(V) = \mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{b}) = 1$ (since $A \times A$ is $1$-monochromatic). Hence by Lemma 1(3), there exist $r^* \in \{1, \dots, d\}$ and a node $v^* \in [L]^{d - r^*}$ such that all $p + 1$ children $(v^*, 1), \dots, (v^*, p + 1)$ are valid and $w_V(v^*) \in \{1, 2, \dots, p - 1, p + 1\}$. By Claim 5.1(3),
  $$\sum_{j=1}^{p + 1} U^{(r^* - 1)}_{\mathbf{a}, (v^*, j)}(\mathbf{b}) = w_V(v^*).$$
  - If $w_V(v^*) \in \{1, \dots, p - 1\}$, pick $c^* := w_V(v^*) \in \{1, \dots, p - 1\}$; then $c^* - w_V(v^*) = 0 \equiv 0 \pmod p$.
  - If $w_V(v^*) = p + 1$, pick $c^* := 1 \in \{1, \dots, p - 1\}$ (valid for every prime $p \ge 2$ since $p - 1 \ge 1$); then $c^* - w_V(v^*) = 1 - (p + 1) = -p \equiv 0 \pmod p$.
  In both cases, the $(r^*, v^*, c^*)$ factor is divisible by $p$ while all other factors are integers, so $F_{\mathbf{a}}(\mathbf{b}) \equiv 0 \pmod p$. $\square_{\text{Claim}}$

**Claim 5.3 (Telescoping Monomial Support Bound).** *Every monomial appearing in the expanded polynomial $F_{\mathbf{a}}(\mathbf{X})$ involves at most $M - D = (p + 1)^d - 2^d$ distinct variables.*

*Proof of Claim 5.3.* For each triple $(r, v, c)$ with $1 \le r \le d$, $v \in [L]^{d - r}$, and $1 \le c \le p - 1$, the factor $c - \sum_{j=1}^{p+1} U^{(r-1)}_{\mathbf{a}, (v, j)}(\mathbf{X})$ is a linear combination of the constant $c$ ($0$ variables) and the polynomials $U^{(r-1)}_{\mathbf{a}, (v, j)}(\mathbf{X})$, each of which depends on at most $2^{r - 1}$ variables by Claim 5.1(1). Because addition does not increase the variable support of individual monomials, every monomial appearing in that factor contains at most $2^{r - 1}$ distinct variables. When we multiply all factors together, each resulting monomial is a product of one monomial from each factor $(r, v, c)$, so the number of distinct variables appearing in it is at most
$$\sum_{r=1}^{d} \sum_{v \in [L]^{d - r}} \sum_{c=1}^{p - 1} 2^{r - 1} = \sum_{r=1}^{d} (p + 1)^{d - r} (p - 1) 2^{r - 1} = \sum_{r=1}^{d} (p + 1)^{d - r} \bigl((p + 1) - 2\bigr) 2^{r - 1}.$$
This sum telescopes identically:
$$\sum_{r=1}^{d} \Bigl(2^{r - 1} (p + 1)^{d - r + 1} - 2^r (p + 1)^{d - r}\Bigr) = 2^0 (p + 1)^d - 2^d (p + 1)^0 = (p + 1)^d - 2^d = M - D. \qquad \square_{\text{Claim}}$$

**Reduction and $\mathbb{Q}$-Linear Independence.** For each $\mathbf{a} \in A$, obtain $F'_{\mathbf{a}}(\mathbf{X}) \in \mathbb{Q}[\mathbf{X}]$ from $F_{\mathbf{a}}(\mathbf{X})$ by iteratively reducing every power $X_x^e$ with $e \ge q$ modulo the monic degree-$q$ polynomial $g(X_x) := \prod_{t=0}^{q-1} (X_x - t)$.
1. Since $g(b_x) = 0$ for all $b_x \in \Sigma$, we have $F'_{\mathbf{a}}(\mathbf{b}) = F_{\mathbf{a}}(\mathbf{b})$ for all $\mathbf{b} \in \Sigma^{[L]^d}$.
2. Replacing $X_x^e$ by a $\mathbb{Q}$-linear combination of $\{1, X_x, \dots, X_x^{q-1}\}$ never introduces a variable not already present in a monomial. Hence every monomial appearing in $F'_{\mathbf{a}}(\mathbf{X})$ contains at most $M - D$ distinct variables, each with exponent in $\{1, \dots, q - 1\}$.
3. Therefore every $F'_{\mathbf{a}}$ belongs to the $\mathbb{Q}$-vector space $\mathcal{W} \subseteq \mathbb{Q}[\mathbf{X}]$ spanned by the monomials $\prod_{x \in S} X_x^{e_x}$ with $S \subseteq [L]^d$, $|S| \le M - D$, and $e_x \in \{1, \dots, q - 1\}$ for $x \in S$. The dimension of $\mathcal{W}$ is
   $$\dim_{\mathbb{Q}}(\mathcal{W}) = \sum_{i=0}^{M - D} (q - 1)^i \binom{M}{i}.$$
4. We show that $\{F'_{\mathbf{a}} : \mathbf{a} \in A\}$ are linearly independent over $\mathbb{Q}$. Suppose $\sum_{\mathbf{a} \in A} \lambda_{\mathbf{a}} F'_{\mathbf{a}} = 0$ in $\mathbb{Q}[\mathbf{X}]$ for rational scalars $\lambda_{\mathbf{a}}$ not all zero. Clearing denominators, we may assume $\lambda_{\mathbf{a}} \in \mathbb{Z}$ for all $\mathbf{a} \in A$, not all zero. Let $e := \min\{v_p(\lambda_{\mathbf{a}}) : \mathbf{a} \in A,\; \lambda_{\mathbf{a}} \neq 0\} \in \mathbb{N}$ be the minimum $p$-adic valuation among the nonzero coefficients, and define $\mu_{\mathbf{a}} := \lambda_{\mathbf{a}} / p^e \in \mathbb{Z}$. Then $\sum_{\mathbf{a} \in A} \mu_{\mathbf{a}} F'_{\mathbf{a}} = 0$ and there exists $\mathbf{b} \in A$ with $p \nmid \mu_{\mathbf{b}}$. Evaluating at $\mathbf{X} = \mathbf{b}$ and applying Claim 5.2 yields
   $$0 = \sum_{\mathbf{a} \in A} \mu_{\mathbf{a}} F_{\mathbf{a}}(\mathbf{b}) \equiv \mu_{\mathbf{b}} F_{\mathbf{b}}(\mathbf{b}) \pmod p.$$
   Since $p$ is prime, $p \nmid \mu_{\mathbf{b}}$, and $p \nmid F_{\mathbf{b}}(\mathbf{b})$, this is a contradiction.

Consequently $|A| \le \dim_{\mathbb{Q}}(\mathcal{W}) = \sum_{i=0}^{M - D} (q - 1)^i \binom{M}{i}$. $\square$

### 5.2 Classical Nondeterministic Lower Bound

**Theorem 6 (Classical Lower Bound for $\mathrm{GEQ}_{p, d, k'}$).** *Let $d \ge 2$ be an integer, let $p \ge 2$ be a prime, set $b := \lceil \log_2(p + 1) \rceil$, and set $k' := 2 d b$. Then:*
$$N(\mathrm{GEQ}_{p, d, k'}) \;\ge\; d \cdot 2^d \log_2(p + 1) - 1.$$

*Proof.* Set $L := p + 1$, $M := L^d$, $D := 2^d$, and $q := 2^{k'}$. Since $b \ge \log_2(p + 1)$, we have $q = 2^{2 d b} \ge (p + 1)^{2d} = M^2$. Moreover, $p \ge 2$ and $d \ge 2$ imply $M \ge 3^2 = 9$, $D \ge 4$, and $M - D = (p + 1)^d - 2^d \ge 5$.

**Step 1 (Binomial tail bound).** Let $t_i := (q - 1)^i \binom{M}{i}$ for $0 \le i \le M - D$. For every $0 \le i \le M - D - 1$, we have $M - i \ge D + 1 \ge 5$ and $i + 1 \le M - D < M$, so
$$\frac{t_{i + 1}}{t_i} = (q - 1)\frac{M - i}{i + 1} > (M^2 - 1)\frac{D + 1}{M}.$$
Since $M \ge 9$, $M^2 - 1 > 2 M$, hence $t_{i + 1} / t_i > 2(D + 1) \ge 10 > 2$. By induction, $t_{M - D - j} \le 2^{-j} t_{M - D}$ for all $0 \le j \le M - D$, whence
$$\sum_{i=0}^{M - D} t_i \;\le\; t_{M - D} \sum_{j=0}^{M - D} 2^{-j} \;<\; 2 t_{M - D} \;=\; 2 (q - 1)^{M - D} \binom{M}{D} \;<\; 2 q^{M - D} \binom{M}{D}.$$
From the power series $e^D = \sum_{n=0}^\infty \frac{D^n}{n!} > \frac{D^D}{D!}$ and $e < 3$, we have $D! > (D / e)^D > (D / 3)^D$, so $\binom{M}{D} \le \frac{M^D}{D!} < \left(\frac{3 M}{D}\right)^D$. Combining with Theorem 5, every $A \subseteq \Sigma^{[L]^d}$ such that $A \times A$ is $1$-monochromatic for $\mathrm{GEQ}_{p, d, k'}$ satisfies
$$|A| \;<\; 2 q^{M - D} \left(\frac{3 M}{D}\right)^D.$$

**Step 2 (Diagonal covering reduction).** Let $R_1, \dots, R_t$ ($t = C^1(\mathrm{GEQ}_{p, d, k'})$) be a $1$-covering of $\mathrm{GEQ}_{p, d, k'}$, with $R_m = A_m \times B_m$. Since $\mathrm{GEQ}_{p, d, k'}(\mathbf{a}, \mathbf{a}) = 1$ for every $\mathbf{a} \in \Sigma^{[L]^d}$, every diagonal pair $(\mathbf{a}, \mathbf{a})$ lies in at least one $R_m$. Setting $A'_m := A_m \cap B_m$, we have:
1. $(\mathbf{a}, \mathbf{a}) \in A_m \times B_m \iff \mathbf{a} \in A'_m$, so $\bigcup_{m=1}^t A'_m = \Sigma^{[L]^d}$, whence $\sum_{m=1}^t |A'_m| \ge q^M$;
2. $A'_m \times A'_m \subseteq A_m \times B_m$, so each $A'_m \times A'_m$ is $1$-monochromatic for $\mathrm{GEQ}_{p, d, k'}$.

Applying Step 1 to every $A'_m$ gives
$$C^1(\mathrm{GEQ}_{p, d, k'}) \;=\; t \;\ge\; \frac{q^M}{\max_{1 \le m \le t} |A'_m|} \;>\; \frac{1}{2} \left(\frac{q D}{3 M}\right)^D.$$
Since $q \ge M^2$ and $D = 2^d \ge 4 > 3$, we have
$$\frac{q D}{3 M} \;\ge\; \frac{4}{3} M \;>\; M \;=\; (p + 1)^d.$$
Taking base-$2$ logarithms and applying Fact 1 ($N(f) = \lceil \log_2 C^1(f) \rceil$) yields
$$N(\mathrm{GEQ}_{p, d, k'}) \;\ge\; \log_2 C^1(\mathrm{GEQ}_{p, d, k'}) \;>\; D \log_2 M - 1 \;=\; d \cdot 2^d \log_2(p + 1) - 1. \qquad \square$$

---

## 6. Main Separation Theorems and Query-Complexity Corollary

For every integer $d \ge 2$, let $p = p(d)$ be the smallest prime satisfying $p \ge 2d$. By Bertrand's postulate (for every integer $m \ge 1$ there exists a prime in $[m, 2m]$), applied to $m = 2d$, we have
$$2d \;\le\; p(d) \;\le\; 4d.$$
Set $b(d) := \lceil \log_2(p(d) + 1) \rceil$, $k'(d) := 2 d b(d)$, and define the explicit total Boolean function family
$$f_d := \mathrm{GEQ}_{p(d),\, d,\, k'(d)} : \{0, 1\}^{n_d} \times \{0, 1\}^{n_d} \to \{0, 1\}, \qquad n_d = k'(d)\bigl(p(d) + 1\bigr)^d.$$

First observe three elementary bounds valid for every $d \ge 2$:
- Since $p(d) + 1 \le 4d + 1 \le 5d < 8d$, we have $\log_2(p(d) + 1) < \log_2 d + 3$, so
  $$b(d) = \lceil \log_2(p(d) + 1) \rceil < \log_2 d + 4 \le 5 \log_2 d \qquad (\text{as } \log_2 d \ge 1).$$
- The function $\phi(x) := \frac{x}{\log_2(x + 2)}$ is strictly increasing on $[1, \infty)$: its derivative is $\frac{\ln 2 \cdot \bigl(\ln(x + 2) - \frac{x}{x + 2}\bigr)}{(\ln(x + 2))^2}$, and for all $x \ge 1$, $\ln(x + 2) \ge \ln 3 > 1 > \frac{x}{x + 2}$.
- Since $p(d) \ge 2d \ge 4$ implies $p(d) \ge 5$, $\log_2(p(d) + 1) \ge \log_2 6 > 2$, so Theorem 6 yields
  $$N(f_d) \;\ge\; d \cdot 2^d \log_2(p(d) + 1) - 1 \;>\; 4 \cdot 2^d - 1 \;>\; 2^d \qquad (\forall\, d \ge 2).$$

### Proof of Theorem 1 (Pure Padded Deutsch–Jozsa Separation)

By Theorem 3 with $k' = 2 d b$, $p + 1 \le 5d$, $\lceil \log_2(d + 1) \rceil \le d b$, and $b \le 5 \log_2 d$:
$$Q_w(f_d) \;\le\; \lceil \log_2(d + 1) \rceil + d b + 6(p + 1) d b \;\le\; (30 d^2 + 2 d) b \;\le\; 31 d^2 b \;\le\; 155 d^2 \log_2 d =: U_1(d).$$
Since $U_1(d) > d^2$, we have $\log_2(U_1(d) + 2) > \log_2(d^2) = 2 \log_2 d$. Moreover $Q_w(f_d) \ge 1$ (as $f_d$ is non-constant, e.g., $f_d(\mathbf{0}, \mathbf{0}) = 1$ while $f_d(\mathbf{0}, \mathbf{b}) = 0$ for any $\mathbf{b}$ with $\mathrm{st}_{V(\mathbf{0}, \mathbf{b})}(\emptyset) = \mathsf{1}$). By monotonicity of $\phi(x) = x / \log_2(x + 2)$ on $[1, \infty)$:
$$\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)} \;\le\; \frac{U_1(d)}{\log_2(U_1(d) + 2)} \;<\; \frac{155 d^2 \log_2 d}{2 \log_2 d} \;=\; \frac{155}{2} d^2 \;<\; 81 d^2.$$
Taking square roots gives $d > \frac{1}{9}\sqrt{\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}}$, and combining with $N(f_d) > 2^d$ yields
$$N(f_d) \;>\; 2^{\,\frac{1}{9}\sqrt{\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}}} \qquad (\forall\, d \ge 2). \qquad \square$$

### Proof of Theorem 2 (Coherent Exact-Grover & Exact `QCMA` Separation)

By Theorem 4 and $b \le 5 \log_2 d$,
$$Q_w(f_d) \;\le\; 48 d^{3/2} b \;\le\; 240 d^{3/2} \log_2 d =: U_2(d).$$
Since $U_2(d) > d^{3/2}$, we have $\log_2(U_2(d) + 2) > \frac{3}{2} \log_2 d$. By monotonicity of $\phi(x)$ on $[1, \infty)$:
$$\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)} \;\le\; \frac{U_2(d)}{\log_2(U_2(d) + 2)} \;<\; \frac{240 d^{3/2} \log_2 d}{\frac{3}{2} \log_2 d} \;=\; 160 d^{3/2}.$$
Since $160^2 = 25600 < 27000 = 30^3$, we have $160^{2/3} < 30$, hence $d > \frac{1}{30}\left(\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}\right)^{2/3}$. Combining with $N(f_d) > 2^d$ gives
$$N(f_d) \;>\; 2^{\,\frac{1}{30}\left(\frac{Q_w(f_d)}{\log_2(Q_w(f_d) + 2)}\right)^{2/3}} \qquad (\forall\, d \ge 2).$$
Similarly, for proof-length-charged exact `QCMA`, Theorem 4 gives $\mathrm{QCMA}_E^{\mathrm{cc}}(f_d) \le 52 d^{3/2} b \le 260 d^{3/2} \log_2 d =: U_3(d)$, giving $\phi(\mathrm{QCMA}_E^{\mathrm{cc}}(f_d)) < \frac{520}{3} d^{3/2}$. Since $(520/3)^2 = \frac{270400}{9} < 32768 = 32^3$, we have $(520/3)^{2/3} < 32$, so
$$N(f_d) \;>\; 2^{\,\frac{1}{32}\left(\frac{\mathrm{QCMA}_E^{\mathrm{cc}}(f_d)}{\log_2(\mathrm{QCMA}_E^{\mathrm{cc}}(f_d) + 2)}\right)^{2/3}} \qquad (\forall\, d \ge 2). \qquad \square$$

### Proof of Corollary 3 (Exact Quantum Weakly Nondeterministic Query Separation)

Consider the underlying total Boolean function $G_{p, d} : \{0, 1\}^{[L]^d} \to \{0, 1\}$ with $p = p(d) \in [2d, 4d]$.

1. **Lower bound $C^1(G_{p, d}) \ge C^1(G_{p, d}, \mathbf{0}) = 2^d$:** We prove by induction on $r \ge 0$ that every hitting set $T \subseteq [L]^r$ intersecting the support of every height-$r$ VALID-1 assignment satisfies $|T| \ge 2^r$. For $r = 0$, $T$ must contain the unique leaf, so $|T| \ge 1 = 2^0$. For $r \ge 1$, suppose $|T| < 2^r$, and partition $T$ into $T_j := \{y \in [L]^{r - 1} : (j, y) \in T\}$ for $j \in [p + 1]$. Since $\sum_{j=1}^{p+1} |T_j| = |T| < 2^r$, at most one index $j_0 \in [p + 1]$ has $|T_{j_0}| \ge 2^{r - 1}$ (pick $j_0 := 1$ if none does). Set subtree $j_0$ identically to $0$ (VALID-0). For each of the remaining $p$ indices $j \neq j_0$, $|T_j| < 2^{r - 1}$, so by the induction hypothesis there exists a height-$(r - 1)$ VALID-1 assignment for subtree $j$ that is identically $0$ on $T_j$. Together these form a height-$r$ VALID-1 assignment that is identically $0$ on $T$, a contradiction. Conversely, $T = \{1, 2\}^d$ (size $2^d$) is a valid $1$-certificate at $\mathbf{0}$ by Claim 5.1(3). Hence $C^1(G_{p, d}, \mathbf{0}) = 2^d$ and $C^1(G_{p, d}) \ge 2^d$.
2. **Upper bound $Q_w^{\mathrm{query}}(G_{p, d}) = O(\sqrt{d})$:** Replacing each communication call to $O_v$ in Theorem 4 by a single quantum phase-oracle query $|y\rangle \mapsto (-1)^{V_{(v, y)}} |y\rangle$ yields:
   - Mode `0`: $1$ query;
   - Mode `(r, A)`: $3$ queries;
   - Mode `(r, B)`: $1$ query (Step A) plus $2 T_p$ queries (Step B, since $W_v$ invokes $\mathcal{O}_v$ twice for $r \ge 2$ and once for $r = 1$), for at most $1 + 2 T_p \le 1 + 6\sqrt{d} = O(\sqrt{d})$ exact quantum queries (and with an uncharged classical proof of length $O(d \log d)$ bits, hence proof-length-charged exact `QCMA` query complexity $O(d \log d)$).
   *(Without Grover, Mode `r` uses at most $p + 1 \le 4d + 1 = O(d)$ exact quantum queries.)*

**Remark (Consistency with Two-Sided Query Complexity Bounds).** Corollary 3 does not contradict Aaronson's quadratic bound $C(h) = O(\mathrm{QC}(h)^2)$ [Aar03] or the quartic bound $D(h) = O(Q_2(h)^4)$ [ABKRT21] for total Boolean functions: those bounds control **two-sided** complexity, whereas $G_{p, d}$ has huge $0$-sided complexity: flipping any of the $p^d$ ones in a VALID-1 input yields an invalid leaf block (hence output $1$), so $s^0(G_{p, d}) \ge p^d$, $C^0(G_{p, d}) \ge p^d$, $\mathrm{QC}^0(G_{p, d}) = \Omega(p^{d/2})$, and $Q_2(G_{p, d}) = \Omega(p^{d/2})$, matching $C(G_{p, d}) = O(\mathrm{QC}(G_{p, d})^2)$. By contrast, one-sided exact verification $Q_w^{\mathrm{query}}$ is unboundedly separated from $C^1$ (already $O(1)$ vs $\log m$ on Le Gall's Hadamard function, and now $O(\sqrt{d})$ vs $2^d$ on $G_{p, d}$).

---

## 7. Remarks on Goal B (Le Gall's Sub-Conjecture for $\mathrm{HEQ}_{k, k'}$)

Goal B (`MFCS06quant-ph.tex` L591–600) conjectures $N(\mathrm{HEQ}_{k, k'}) = \Omega(k k')$ for arbitrary $k' \ge 1$. While our primary contribution is the unconditional resolution of Goal A, we briefly record the exact status of Goal B:

1. **Exact boundary $k' = 1$:** For $k' = 1$, $\delta(a_i, b_i) = a_i \oplus b_i$ is additive over $\mathbb{F}_2$, so $\mathrm{HEQ}_{k, 1}(\mathbf{a}, \mathbf{b}) = 0 \iff \mathbf{a} \oplus \mathbf{b} \in \mathscr{H}'_k \setminus \{\mathbf{0}\}$, where $\mathscr{H}'_k$ is the $k$-dimensional punctured Hadamard subspace of $\mathbb{F}_2^{2^k - 1}$. Any diagonal $1$-monochromatic rectangle $A \times A$ contains at most one element per coset of $\mathscr{H}'_k$, giving $|A| \le 2^{2^k - 1 - k}$ and hence $N(\mathrm{HEQ}_{k, 1}) \ge k$ (matching the $O(k)$ upper bound).
2. **Monotonicity bounds:** Restricting the alphabet $\Sigma$ to $\{0, 1\}$ embeds $\mathrm{HEQ}_{k, 1}$ into $\mathrm{HEQ}_{k, k'}$, giving $N(\mathrm{HEQ}_{k, k'}) \ge k$ for all $k, k' \ge 1$. Conversely, for $k_0 \le k$, replicating each coordinate $\mathbf{i} \in \mathbb{F}_2^{k_0} \setminus \{\mathbf{0}\}$ across all $(\mathbf{i}, \mathbf{j}) \in \mathbb{F}_2^{k_0} \times \mathbb{F}_2^{k - k_0}$ and fixing $a_{(\mathbf{0}, \mathbf{j})} = b_{(\mathbf{0}, \mathbf{j})} = 0$ embeds $\mathrm{HEQ}_{k_0, k'}$ into $\mathrm{HEQ}_{k, k'}$ (any $\mathbf{w} = (\mathbf{w}_1, \mathbf{w}_2)$ matching $\delta$ on $(\mathbf{0}, \mathbf{j})$ must have $\mathbf{w}_2 = \mathbf{0}$), yielding $N(\mathrm{HEQ}_{k, k'}) \ge N(\mathrm{HEQ}_{k_0, k'}) = \Omega(k'^2)$ for $k' \le 2k$ via Le Gall's Theorem 3.
3. **Remaining open regime:** Thus $N(\mathrm{HEQ}_{k, k'}) = \Omega(\max(k, k'^2))$ holds for all $k' \le 2k$ and $\Omega(k k')$ holds for all $k' \ge 2k$; the conjecture remains open for $1 \ll k' \ll k$ (e.g., $k' = \Theta(\sqrt{k})$). Direct computation at $k = 3, q = 3$ confirms that even the exact $\mathbb{F}_2$-rank of Le Gall's polynomial family ($827$ vs the BSW sum $939$ and target $3^4 = 81$) does not drop to $q^{2^k - 1 - k}$, substantiating Le Gall's observation that proving Goal B requires a technique beyond the Babai–Snevily–Wilson polynomial span.

---

## References

- **[Aar03]** S. Aaronson, *"Quantum Certificate Complexity"*, Proc. 18th IEEE CCC, pp. 171–178, 2003.
- **[ABKRT21]** S. Aaronson, S. Ben-David, R. Kothari, S. Rao, and A. Tal, *"Degree vs. Approximate Degree and Quantum Implications of Huang's Sensitivity Theorem"*, Proc. 53rd ACM STOC, pp. 1330–1342, 2021 (`arXiv:2010.12629`).
- **[BSW95]** L. Babai, H. Snevily, and R. M. Wilson, *"A New Proof of Several Inequalities on Codes and Sets"*, J. Combin. Theory Ser. A **71**(1):146–153, 1995.
- **[dW03]** R. de Wolf, *"Nondeterministic Quantum Query and Communication Complexity"*, SIAM J. Comput. **32**(3):681–699, 2003.
- **[Hro97]** J. Hromkovič, *Communication Complexity and Parallel Computation*, Springer-Verlag, 1997.
- **[LG05]** F. Le Gall, *"Quantum Weakly Nondeterministic Communication Complexity"*, `arXiv:quant-ph/0511025` (2005); *Proc. 31st MFCS 2006*, LNCS 4162, pp. 658–669 (`DOI:10.1007/11821069_57`); *Theoret. Comput. Sci.* **486**:43–49, 2013 (`DOI:10.1016/j.tcs.2012.12.015`).
- **[SV13]** X. Sun and M. Villagra, *"Exponential Quantum-Classical Gaps in Multiparty Nondeterministic Communication Complexity"*, *ECCC TR13-110*, August 2013 (multiparty strong `NQP` vs `QCMA`, distinct from two-party exact weak nondeterminism $Q_w$ vs $N$).
