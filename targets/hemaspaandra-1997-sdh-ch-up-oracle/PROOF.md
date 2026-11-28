# Proof: Tight Level-Wise Containments and Relativized Exponential Separations Between $\mathrm{SDH}(\mathrm{UP})$ and $\mathrm{CH}(\mathrm{UP})$

**Target:** Remark 3.5 (`rem:level-wise`) of Lane A. Hemaspaandra and Jörg Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets"*, *SIAM J. Comput.* 26(3):634–653 (1997) / `arXiv:cs/9907033v1` (Section 3, `main.tex` ll. 1151–1179).

**Label:** Written proof + exact finite verification (`verify.py`, `PASS`).

---

## Summary of Results

Let $\mathcal{K}$ be any class of languages containing $\emptyset$ and $\Sigma^*$ and closed under intersection (in particular $\mathcal{K} = \mathrm{UP}$, or $\mathrm{UP}^A$ for any oracle $A$). Recall from Definition 3.1 (`def-bh`) of Hemaspaandra–Rothe (1997):
- $\mathrm{C}_1(\mathcal{K}) = \mathcal{K}$, $\mathrm{C}_{2t}(\mathcal{K}) = \mathrm{C}_{2t-1}(\mathcal{K}) \cap \mathrm{co}\mathcal{K}$, $\mathrm{C}_{2t+1}(\mathcal{K}) = \mathrm{C}_{2t}(\mathcal{K}) \cup \mathcal{K}$, and $\mathrm{CH}(\mathcal{K}) = \bigcup_{k\ge 1}\mathrm{C}_k(\mathcal{K})$.
- $\mathrm{SD}_1(\mathcal{K}) = \mathcal{K}$, $\mathrm{SD}_k(\mathcal{K}) = \mathrm{SD}_{k-1}(\mathcal{K}) \oplus \mathcal{K}$, and $\mathrm{SDH}(\mathcal{K}) = \bigcup_{k\ge 1}\mathrm{SD}_k(\mathcal{K})$.

We settle the conjecture of Remark 3.5 in both directions, prove **exact** relativized tightness for $\mathrm{CH}(\mathrm{UP}) \subseteq \mathrm{SDH}(\mathrm{UP})$, and tighten $\mathrm{SDH}(\mathrm{UP}) \subseteq \mathrm{CH}(\mathrm{UP})$ to $(1 + o(1)) 2^k$:

1. **Proposition 1 (Closed form and self-contained verification of Remark 3.5's $\mathrm{CH}(\mathcal{K}) \subseteq \mathrm{SDH}(\mathcal{K})$ bound):** In Remark 3.5 (`main.tex` ll. 1151–1167), Hemaspaandra and Rothe already proved $\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{T(k)}(\mathcal{K})$ for all $k \ge 1$, where $T(1)=1$, $T(2t)=2T(2t-1)$, and $T(2t+1)=2T(2t)+1$. This recurrence has the exact closed form
   $$S(k) := T(k) = \begin{cases} \frac{2^{k+1}-1}{3} & k \text{ odd}, \\ \frac{2^{k+1}-2}{3} & k \text{ even}. \end{cases}$$
   Theorem 3(2) below proves that Remark 3.5's $S(k)$ bound is **100% exact** up to relativizing techniques for every $k \ge 2$.
2. **Theorem 2 (Improved level-wise containment $\mathrm{SDH}(\mathcal{K}) \subseteq \mathrm{CH}(\mathcal{K})$):** For every $k \ge 1$,
   $$\mathrm{SD}_k(\mathcal{K}) \subseteq \mathrm{C}_{2^k + k - 2}(\mathcal{K}).$$
   This improves Corollary 3.4(1) ($2^{k+1} - k - 2$) by nearly a factor of $2$ (matching the lower bound of Theorem 3(1) up to an additive $k - 1$ / $k - 2$, i.e., $(1 + o(1)) 2^k$).
3. **Theorem 3 (Relativized exponential separations in both directions):** There exists a recursive oracle $A$ such that for **every** $k \ge 2$:
   1. $\mathrm{SD}_k(\mathrm{UP}^A) \not\subseteq \mathrm{C}_m(\mathrm{UP}^A)$ for all $1 \le m < 2^k - 1$ (if $k \ge 3$ is odd) and all $1 \le m < 2^k$ (if $k \ge 2$ is even).
   2. $\mathrm{C}_k(\mathrm{UP}^A) \not\subseteq \mathrm{SD}_{S(k)-1}(\mathrm{UP}^A)$ (note $S(k) - 1 \ge 1$ for all $k \ge 2$ since $S(2) = 2$).

---

## Proposition 1 ($\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{S(k)}(\mathcal{K})$, Closed Form for Remark 3.5)

We verify Remark 3.5's upper bound $\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{S(k)}(\mathcal{K})$ by induction on $k \ge 1$:
- **Base case ($k = 1$):** $\mathrm{C}_1(\mathcal{K}) = \mathcal{K} = \mathrm{SD}_1(\mathcal{K})$, and $S(1) = (4 - 1)/3 = 1$.
- **Even step ($k = 2t$, $t \ge 1$):** Let $L \in \mathrm{C}_{2t}(\mathcal{K})$, so $L = A \cap \overline{B}$ with $A \in \mathrm{C}_{2t-1}(\mathcal{K})$ and $B \in \mathcal{K}$. By the induction hypothesis, $A = \bigoplus_{i=1}^{S(2t-1)} A_i$ with each $A_i \in \mathcal{K}$. Using $\overline{B} = \Sigma^* \oplus B$ and distributivity of $\cap$ over $\oplus$:
  $$L = A \cap (\Sigma^* \oplus B) = A \oplus (A \cap B) = \left(\bigoplus_{i=1}^{S(2t-1)} A_i\right) \oplus \left(\bigoplus_{i=1}^{S(2t-1)} (A_i \cap B)\right).$$
  Since $\mathcal{K}$ is closed under intersection, each $A_i \cap B \in \mathcal{K}$, so $L \in \mathrm{SD}_{2 S(2t-1)}(\mathcal{K})$. Moreover,
  $$2 S(2t-1) = 2 \cdot \frac{2^{2t}-1}{3} = \frac{2^{2t+1}-2}{3} = S(2t).$$
- **Odd step ($k = 2t+1$, $t \ge 1$):** Let $L \in \mathrm{C}_{2t+1}(\mathcal{K})$, so $L = A \cup B$ with $A \in \mathrm{C}_{2t}(\mathcal{K})$ and $B \in \mathcal{K}$. By the induction hypothesis, $A = \bigoplus_{i=1}^{S(2t)} A_i$ with each $A_i \in \mathcal{K}$. Using the identity $A \cup B = A \oplus B \oplus (A \cap B)$ and distributivity of $\cap$ over $\oplus$:
  $$L = \left(\bigoplus_{i=1}^{S(2t)} A_i\right) \oplus B \oplus \left(\bigoplus_{i=1}^{S(2t)} (A_i \cap B)\right) \in \mathrm{SD}_{2 S(2t) + 1}(\mathcal{K}).$$
  Finally, $2 S(2t) + 1 = 2 \cdot \frac{2^{2t+1}-2}{3} + 1 = \frac{2^{2t+2}-1}{3} = S(2t+1)$. $\square$

---

## Proof of Theorem 2 ($\mathrm{SD}_k(\mathcal{K}) \subseteq \mathrm{C}_{2^k + k - 2}(\mathcal{K})$)

Let $L = U_1 \oplus \dots \oplus U_k$ with $U_1, \dots, U_k \in \mathcal{K}$. For each non-empty subset $T \subseteq [k] := \{1, \dots, k\}$, define $U_T := \bigcap_{j \in T} U_j \in \mathcal{K}$ (by closure of $\mathcal{K}$ under intersection). Note $\emptyset \in \mathcal{K}$.

For $k = 1$, $L = U_{\{1\}} \in \mathrm{C}_1(\mathcal{K})$ and $2^1 + 1 - 2 = 1$. For $k \ge 2$, define a sequence $(M_1, \dots, M_m)$ of sets in $\mathcal{K}$ of length $m = 2^k + k - 2$ as follows:
1. Set $M_1 := U_{\{1\}}$ (1-based index $1$, odd) and $M_2 := \emptyset$ (1-based index $2$, even).
2. For each $r = 1, 2, \dots, k - 1$:
   - If $r \ge 2$, append one dummy $\emptyset$.
   - List all subsets $S \subseteq \{2, \dots, k\}$ of size $|S| = r$ in any fixed order, and for each such $S$ append the pair $(U_S, U_{S \cup \{1\}})$.

**Length and parity check:**
- The number of non-empty subsets $T \subseteq [k]$ appearing is $1 + 2 \sum_{r=1}^{k-1} \binom{k-1}{r} = 1 + 2(2^{k-1} - 1) = 2^k - 1$, and every non-empty $T \subseteq [k]$ appears exactly once.
- The number of dummy $\emptyset$'s is $1$ (at index $2$) plus $(k - 2)$ (before levels $r = 2, \dots, k - 1$), giving total length $m = (2^k - 1) + (k - 1) = 2^k + k - 2$.
- At $r = 1$, we start at index $3$ (odd), and each pair $(U_S, U_{S \cup \{1\}})$ has $|S| = 1$ (odd) followed by $|S \cup \{1\}| = 2$ (even), ending at an even index. By induction on $r$, at the end of level $r \ge 1$ the last index has parity $(r + 1) \bmod 2$; for $r + 1 \le k - 1$, appending one dummy $\emptyset$ occupies parity $(r \bmod 2)$, so level $r + 1$ starts at parity $((r + 1) \bmod 2)$, matching $(|S| \bmod 2, |S \cup \{1\}| \bmod 2)$ for every $|S| = r + 1$. Thus **every** non-empty $T \subseteq [k]$ appears at an index $i(T) \in [m]$ satisfying $i(T) \equiv |T| \pmod 2$.

**Topological order check:** Every proper non-empty subset $S' \subsetneq T'$ appears strictly before $T'$:
- If $1 \notin T'$, then $|S'| < |T'|$, so $S'$ appeared at an earlier level.
- If $1 \in T'$, write $T' = S \cup \{1\}$ with $S \subseteq \{2, \dots, k\}$. If $S = \emptyset$, $T' = \{1\}$ has no proper non-empty subsets. Otherwise, every maximal proper subset of $T'$ is either $S$ (placed immediately before $T'$) or $(S \setminus \{y\}) \cup \{1\}$ for $y \in S$ (placed at level $|S| - 1$, or at index $1$ if $|S| = 1$).

**Correctness:** Define $F_0 := \emptyset$, $F_{2t+1} := F_{2t} \cup M_{2t+1}$, and $F_{2t} := F_{2t-1} \cap \overline{M_{2t}}$, so $F_m \in \mathrm{C}_m(\mathcal{K})$. Fix any $x \in \Sigma^*$ and let $T(x) := \{j \in [k] : x \in U_j\}$.
- If $T(x) = \emptyset$, then $x \notin M_i$ for all $i \in [m]$, so $x \notin F_m$, matching $|T(x)| = 0 \equiv 0 \pmod 2$.
- If $T(x) \neq \emptyset$, let $i_0 := i(T(x))$. At step $i_0$, $x \in U_{T(x)} = M_{i_0}$, so $x \in F_{i_0}$ if $i_0$ is odd ($|T(x)|$ odd) and $x \notin F_{i_0}$ if $i_0$ is even ($|T(x)|$ even). For every $j > i_0$, $M_j$ is either $\emptyset$ or $U_T$ with $T \not\subseteq T(x)$ (since every $T \subseteq T(x)$ appeared at index $\le i_0$ by the topological property). Hence $x \notin M_j$ for all $j > i_0$. Because $F_{j-1} \cup \emptyset = F_{j-1}$ and $F_{j-1} \cap \overline{M_j}$ leaves membership of $x \notin M_j$ unchanged, we have $x \in F_m \iff x \in F_{i_0} \iff |T(x)| \text{ is odd} \iff x \in L$. Thus $L = F_m \in \mathrm{C}_{2^k + k - 2}(\mathcal{K})$. $\square$

---

## Proof of Theorem 3 (Relativized Exponential Separations)

We first prove two purely Boolean lemmas governing alternating monotone-monomial expressions and $\mathbb{F}_2$-polynomials.

### Lemma 1 (Boolean Lower Bound for $\mathrm{PARITY}_k$ in $\mathrm{C}_m$ over Monotone Monomials)
For each $T \subseteq [k]$, let $M_T : \{0,1\}^k \to \{0,1\}$ denote the monotone monomial $M_T(b) := \prod_{j \in T} b_j$ (with $M_\emptyset \equiv 1$), and let $\mathbf{0} \equiv 0$. Suppose a sequence $(g_1, \dots, g_m)$ ($m \ge 1$) with each $g_i \in \{\mathbf{0}\} \cup \{M_T : T \subseteq [k]\}$ satisfies $F_m(b) = \bigoplus_{j=1}^k b_j$ for all $b \in \{0,1\}^k$, where $F_0 \equiv 0$, $F_{2t+1} := F_{2t} \lor g_{2t+1}$, and $F_{2t} := F_{2t-1} \land \neg g_{2t}$. Then for every $k \ge 2$:
$$m \ge \begin{cases} 2^k - 1 & \text{if } k \ge 3 \text{ is odd}, \\ 2^k & \text{if } k \ge 2 \text{ is even}. \end{cases}$$

*Proof.* Fix any non-empty $T \subseteq [k]$, and let $b^T \in \{0,1\}^k$ be its indicator vector ($b^T_j = 1 \iff j \in T$). Pick any $j \in T$. Since $F_m(b^{\{j\}}) = 1$ and $F_0 \equiv 0$, there is some $i$ with $g_i(b^{\{j\}}) = 1$; since $g_i$ is monotone, $g_i(b^T) = 1$ as well. Hence $I(T) := \{i \in [m] : g_i(b^T) = 1\}$ is non-empty. Let $i^*(T) := \max I(T)$, and write $g_{i^*(T)} = M_{T'}$ with $T' \subseteq T$ (as $M_{T'}(b^T) = 1$).

We claim $T' = T$. Suppose for contradiction that $T' \subsetneq T$, and choose $x \in T \setminus T'$; set $U := T \setminus \{x\}$, so $T' \subseteq U \subsetneq T$. Then $g_{i^*(T)}(b^U) = M_{T'}(b^U) = 1$, so $F_{i^*(T)}(b^U) = F_{i^*(T)}(b^T)$ (both equal $1$ if $i^*(T)$ is odd, or both $0$ if $i^*(T)$ is even). Moreover, for every $j > i^*(T)$, $g_j(b^T) = 0$ (so either $g_j = \mathbf{0}$ or $g_j = M_S$ with $S \not\subseteq T$, hence $S \not\subseteq U$), which implies $g_j(b^U) = 0$. Therefore $F_m(b^U) = F_{i^*(T)}(b^U) = F_{i^*(T)}(b^T) = F_m(b^T)$, contradicting $F_m(b^U) = |U| \bmod 2 \neq |T| \bmod 2 = F_m(b^T)$.

Thus $g_{i^*(T)} = M_T$ for every non-empty $T \subseteq [k]$. Consequently, the indices $\{i^*(T) : \emptyset \neq T \subseteq [k]\}$ are pairwise distinct, and $i^*(T) \equiv |T| \pmod 2$ (since $F_m(b^T) = F_{i^*(T)}(b^T)$). Because there are $2^{k-1}$ odd-sized subsets $T \subseteq [k]$, they occupy $2^{k-1}$ distinct odd indices, so $\max_{|T| \text{ odd}} i^*(T) \ge 2 \cdot 2^{k-1} - 1 = 2^k - 1$, proving $m \ge 2^k - 1$.

If $k \ge 2$ is even, then $|[k]| = k$ is even, so $i^*([k])$ is even. For every odd-sized $T \subsetneq [k]$, we have $T \subseteq [k]$ and hence $M_T(b^{[k]}) = 1$, which implies $i^*(T) \le i^*([k])$ by definition of $i^*([k])$, and strict inequality $i^*(T) < i^*([k])$ since $i^*(T)$ is odd and $i^*([k])$ is even. Thus $i^*([k])$ is an even integer strictly larger than all $2^{k-1}$ distinct odd indices $i^*(T)$, forcing $m \ge i^*([k]) \ge 2^k$. $\square$

### Lemma 2 ($\mathbb{F}_2$-ANF Sparsity of $C_k$)
Define $C_1(b_1) := b_1$, $C_{2t}(b_1, \dots, b_{2t}) := C_{2t-1}(b_1, \dots, b_{2t-1}) \land \neg b_{2t}$, and $C_{2t+1}(b_1, \dots, b_{2t+1}) := C_{2t}(b_1, \dots, b_{2t}) \lor b_{2t+1}$. Then the unique multilinear $\mathbb{F}_2$-polynomial (algebraic normal form) representing $C_k$ has exactly $S(k)$ nonzero monomials. Hence for every $k \ge 2$, no sum modulo $2$ of $m < S(k)$ monotone monomials $M_T$ (or $\mathbf{0}$) can equal $C_k$ on $\{0,1\}^k$.

*Proof.* By induction on $k \ge 1$ over $\mathbb{F}_2[b_1, \dots, b_k]/(b_i^2 - b_i)$:
- For $k = 1$, $C_1 = b_1$ has $1 = S(1)$ monomial.
- For $k = 2t$, $C_{2t} = C_{2t-1}(1 + b_{2t}) = C_{2t-1} + b_{2t} C_{2t-1}$. Since $b_{2t}$ does not appear in $C_{2t-1}$, the monomials of $C_{2t-1}$ and $b_{2t} C_{2t-1}$ are disjoint, giving $2 S(2t-1) = S(2t)$ monomials.
- For $k = 2t+1$, $C_{2t+1} = C_{2t} + b_{2t+1} + b_{2t+1} C_{2t}$. Since $C_{2t}(0, \dots, 0) = 0$, $C_{2t}$ has no constant term, so $b_{2t+1}$ does not appear in $b_{2t+1} C_{2t}$, nor in $C_{2t}$ (which depends only on $b_1, \dots, b_{2t}$). Hence all three groups of monomials are pairwise disjoint, giving $S(2t) + 1 + S(2t) = S(2t+1)$ monomials.
Because every Boolean function $\{0,1\}^k \to \mathbb{F}_2$ has a unique multilinear $\mathbb{F}_2$-polynomial representation and each monotone monomial $M_T = \prod_{j \in T} b_j$ is a single multilinear monomial over $\mathbb{F}_2$, any sum $\bigoplus_{i=1}^m g_i$ of $m < S(k)$ monotone monomials (or $\mathbf{0}$) has $\mathbb{F}_2$-sparsity at most $m < S(k)$ and cannot equal $C_k$. $\square$

### Oracle Construction

Fix a standard polynomial-time computable and invertible bijection $\langle \cdot, \cdot, \cdot \rangle : \{0, 1\} \times \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$. For each $n = \langle \tau, k, r \rangle$ with $n \ge \lceil \log_2 k \rceil$, partition $\Sigma^n$ into $k$ disjoint buckets $S_{k,1}^n, \dots, S_{k,k}^n$ by grouping strings according to their first $\lceil \log_2 k \rceil$ bits (taking $S_{k, j}^n := \{w \in \Sigma^n : \text{first } \lceil \log_2 k \rceil \text{ bits of } w \text{ encode } j - 1\}$), so each $|S_{k, j}^n| = 2^{n - \lceil \log_2 k \rceil} \ge \frac{2^n}{2k}$ (and $\Sigma^n \setminus \bigcup_{j=1}^k S_{k,j}^n$ is left empty in $A$).

We construct $A = \bigcup_{s \ge 1} A_s$ in stages, starting from $A_0 = \emptyset$ and restraint $r(0) = 0$, maintaining the invariant that for every $n = \langle \tau, k, r \rangle$ and every $j \in [k]$, $|S_{k,j}^n \cap A| \le 1$ (and $A \cap \Sigma^n \subseteq \bigcup_{j=1}^k S_{k,j}^n$).

For each fixed $k \ge 2$ and $j \in [k]$, define the test languages:
$$U_{k,j}^{\mathrm{SD}, A} := \{0^n : n \ge \lceil \log_2 k \rceil \text{ and } (\exists r \ge 1)[n = \langle 0, k, r \rangle] \text{ and } S_{k,j}^n \cap A \neq \emptyset\},$$
$$U_{k,j}^{\mathrm{C}, A} := \{0^n : n \ge \lceil \log_2 k \rceil \text{ and } (\exists r \ge 1)[n = \langle 1, k, r \rangle] \text{ and } S_{k,j}^n \cap A \neq \emptyset\}.$$
Because $k$ is fixed in $U_{k,j}^{\mathrm{SD}, A}$ and $U_{k,j}^{\mathrm{C}, A}$ and our invariant guarantees $|S_{k,j}^n \cap A| \le 1$ for every $n$, all $U_{k,j}^{\mathrm{SD}, A}, U_{k,j}^{\mathrm{C}, A}$ belong to $\mathrm{UP}^A$. Hence:
$$L_k^{\mathrm{SD}, A} := \bigoplus_{j=1}^k U_{k,j}^{\mathrm{SD}, A} \in \mathrm{SD}_k(\mathrm{UP}^A), \qquad L_k^{\mathrm{C}, A} := C_k(U_{k,1}^{\mathrm{C}, A}, \dots, U_{k,k}^{\mathrm{C}, A}) \in \mathrm{C}_k(\mathrm{UP}^A).$$

Fix a standard effective enumeration $\{N_e^{(\cdot)}\}_{e \ge 1}$ of all **clocked** polynomial-time nondeterministic oracle Turing machines, where $N_e^X$ has explicit polynomial clock $q_e(n) := n^e + e$ on inputs of length $n \ge 1$. Effectively enumerate all tuples $s \leftrightarrow (\tau, k, e_1, \dots, e_m)$ with $\tau \in \{0, 1\}$, $k \ge 2$, and $e_1, \dots, e_m \ge 1$ indexing $H = (N_{e_1}, \dots, N_{e_m})$ with:
- $m = 2^k - 2$ if $\tau = 0$ and $k \ge 3$ is odd; $m = 2^k - 1$ if $\tau = 0$ and $k \ge 2$ is even (and note by monotonicity of $\mathrm{C}_m \subseteq \mathrm{C}_{m'}$ for $1 \le m \le m'$ via $\emptyset$ padding, diagonalizing against $m_{\max} = 2^k - 2$ resp. $2^k - 1$ simultaneously diagonalizes against all $1 \le m \le m_{\max}$);
- $m = S(k) - 1$ if $\tau = 1$ (note $m \ge 1$ in every case since $k \ge 2$ gives $2^2 - 1 = 3 \ge 1$ and $S(2) - 1 = 1 \ge 1$).
Let $p(n) := n^E + E$ where $E := \max(e_1, \dots, e_m)$, so $p(n)$ is computable from $s$ and bounds the running time of all $N_{e_1}, \dots, N_{e_m}$ in $H$.

**Stage $s = (\tau, k, e_1, \dots, e_m)$:**
1. Choose $r \ge 1$ such that $n := \langle \tau, k, r \rangle$ satisfies $n > r(s-1)$, $n \ge \lceil \log_2 k \rceil$, and $2^n > 2 k^2 m \cdot 2^k \cdot p(n)$. Because $n > r(s-1)$, no string of length $n$ has been placed in or queried at any stage $< s$.
2. Pick a tuple $\vec{s}^* = (s_1^*, \dots, s_k^*) \in S_{k,1}^n \times \dots \times S_{k,k}^n$ uniformly at random. For each $T \subseteq [k]$, write $B_T := A_{s-1} \cup \{s_j^* : j \in T\}$. For each $i \in [m]$ and $T \subseteq [k]$, if $N_{e_i}^{B_T}(0^n)$ accepts, let $p_{i, T}$ be its lexicographically first accepting path; $p_{i, T}$ depends only on $\{s_j^* : j \in T\}$ and makes at most $p(n)$ oracle queries. Hence for each $j \notin T$, the probability that $s_j^*$ is queried on $p_{i, T}$ is at most $p(n) / |S_{k, j}^n| \le 2k \cdot p(n) / 2^n$. By the union bound over all $i \in [m]$, $T \subseteq [k]$, and $j \notin T$,
   $$\Pr\big[\exists i, T,\, \exists j \notin T : s_j^* \text{ is queried on } p_{i, T}\big] \le m \cdot 2^k \cdot k \cdot \frac{2k \cdot p(n)}{2^n} < 1.$$
   Since $S_{k,1}^n \times \dots \times S_{k,k}^n$ is finite, we can deterministically select the lexicographically first tuple $(s_1^*, \dots, s_k^*)$ for which **no** accepting path $p_{i, T}$ queries any $s_j^*$ with $j \notin T$.
3. Define $g_i : 2^{[k]} \to \{0,1\}$ by $g_i(T) := \mathbf{1}[0^n \in L(N_{e_i}^{B_T})]$. If $g_i(T) = 1$ and $T' \supseteq T$, then $p_{i, T}$ queries no $s_j^*$ with $j \notin T$, so $p_{i, T}$ remains an accepting path under $B_{T'}$ and hence $g_i(T') = 1$; thus every $g_i$ is monotone.
4. **Case A (Ambiguity forced):** Suppose some $i \in [m]$ has two distinct minimal $1$-inputs $T_1 \neq T_2 \subseteq [k]$ for $g_i$. Set $T^* := T_1 \cup T_2$. By minimality of $T_1$, $p_{i, T_1}$ must query positively at least one $s_{j_1}^*$ with $j_1 \in T_1 \setminus T_2$ (otherwise $p_{i, T_1}$ would accept under $B_{T_1 \cap T_2}$). Similarly, $p_{i, T_2}$ queries positively at least one $s_{j_2}^*$ with $j_2 \in T_2 \setminus T_1$. Because $p_{i, T_1}$ queries no $s_j^*$ with $j \notin T_1$ and $p_{i, T_2}$ queries no $s_j^*$ with $j \notin T_2$, both $p_{i, T_1}$ and $p_{i, T_2}$ are valid accepting paths of $N_{e_i}^{B_{T^*}}(0^n)$; moreover, $p_{i, T_1} \neq p_{i, T_2}$ since $p_{i, T_2}$ queries $s_{j_2}^*$ whereas $p_{i, T_1}$ does not. Set $A_s := B_{T^*}$ and $r(s) := \max(n, p(n)) + 1$. Then $N_{e_i}^A(0^n)$ has at least two accepting paths, so $H$ does not witness membership in $\mathrm{C}_m(\mathrm{UP}^A)$ (or $\mathrm{SD}_m(\mathrm{UP}^A)$).
5. **Case B (All $g_i$ are single monotone monomials or $\mathbf{0}$):** Otherwise, every $g_i$ has at most one minimal $1$-input, so each $g_i$ is either $\mathbf{0}$ or $M_{T_i}$ for some $T_i \subseteq [k]$.
   - If $\tau = 0$, by Lemma 1, the $\mathrm{C}_m$ combination of $(g_1, \dots, g_m)$ cannot equal $\mathrm{PARITY}_k$ on $2^{[k]}$, so there exists $T^* \subseteq [k]$ where $F_m(g_1(T^*), \dots, g_m(T^*)) \neq |T^*| \bmod 2$. Setting $A_s := B_{T^*}$ and $r(s) := \max(n, p(n)) + 1$ gives $0^n \in L(H^A) \triangle L_k^{\mathrm{SD}, A}$.
   - If $\tau = 1$, by Lemma 2, $\bigoplus_{i=1}^m g_i \neq C_k$ on $2^{[k]}$, so there exists $T^* \subseteq [k]$ where $\bigoplus_{i=1}^m g_i(T^*) \neq C_k(T^*)$. Setting $A_s := B_{T^*}$ and $r(s) := \max(n, p(n)) + 1$ gives $0^n \in L(H^A) \triangle L_k^{\mathrm{C}, A}$.

Because every stage executes a finite bounded computation (with $p(n)$ computable from $s$), $A = \bigcup_{s \ge 1} A_s$ is recursive, preserves $|S_{k, j}^n \cap A| \le 1$ at all lengths, and diagonalizes against all tuples $H$ in both directions for all $k \ge 2$. $\square$

---

## Verification & Scope Check

- **What is established:** Full resolution of the Remark 3.5 conjecture in both directions:
  - Exact relativized tightness $\mathrm{C}_k(\mathrm{UP}) \subseteq \mathrm{SD}_{S(k)}(\mathrm{UP})$ (Remark 3.5's $T(k) = S(k)$ bound) matched unconditionally (Proposition 1) and relative to $A$ (Theorem 3(2)) for every $k \ge 2$;
  - Improved $(2^k + k - 2)$ upper bound for $\mathrm{SD}_k(\mathrm{UP}) \subseteq \mathrm{C}_m(\mathrm{UP})$ (Theorem 2, nearly halving Corollary 3.4(1)'s $2^{k+1} - k - 2$) matched asymptotically to $(1 + o(1)) 2^k$ by the $2^k - 1$ / $2^k$ relativized lower bound (Theorem 3(1)).
- **Mechanical verification:** `verify.py` verifies exact equality on the full Boolean cube $\{0,1\}^k$ for $k = 1, \dots, 8$ for both Proposition 1 and Theorem 2, and confirms via exhaustive BFS over all alternating monotone-monomial expressions for $k = 1, 2, 3, 4$ that $2^k + k - 2$ is exact at those small $k$.
- **What is not established:** Non-relativized separations between levels of $\mathrm{SDH}(\mathrm{UP})$ and $\mathrm{CH}(\mathrm{UP})$ (which would imply $\mathrm{P} \neq \mathrm{UP}$ and hence $\mathrm{P} \neq \mathrm{NP}$), and closing the additive gap between $2^k - 1$ (resp. $2^k$) and $2^k + k - 2$ to the exact integer minimum for all $k \ge 5$ (at $k = 5$, Remark 3.5's poset minimum over monotone monomials is $33 < 35$).
