# Affirmative Resolution of Szegedy's Problem 2 (`arXiv:1506.06456v1` §2)

## Exact Statement and Source

- **Primary source:** Mario Szegedy, *"An $O(n^{0.4732})$ upper bound on the complexity of the GKS communication game"*, `arXiv:1506.06456v1` / `ECCC TR15-102` (June 2015), Section 2, Problem 2 (`main.tex`, lines 322–324), with the game definition in Section 1 (`main.tex`, lines 123–149) and the hypercube Divider–Chooser equivalence in Section 3 (`main.tex`, lines 330–337).
- **Exact quoted statement (`main.tex`, lines 322–324):**
  > **Problem 2.** *Is there a $(O(\sqrt{n}),n)$ strategy in which Alice always answers with zero in the first $n- O(\sqrt{n})$ steps?*
- **Answer:** **Yes.** We construct an explicit, order-oblivious $(2\lceil\sqrt{n}\rceil, n)$ strategy for every integer $n \ge 1$ in which Alice always answers $0$ in the first $n - m$ steps with $1 \le m \le \max(1, 2\lceil\sqrt{n}\rceil - 3) < 2\sqrt{n}$ (Corollary 1), and asymptotically a $((\sqrt{2} + o(1))\sqrt{n}, n)$ strategy answering $0$ in the first $n - (\sqrt{2} + o(1))\sqrt{n}$ steps (Corollary 2).
- **Label:** Written proof, internally audited (mechanically verified by exact integer arithmetic in `verify.py` and independent `notes/check-66-verify.py`; blind Pro adversarial audit PASS by `audit-106`; Gate 3 novelty check PASS; not externally peer-reviewed).

---

## 1. Definitions and Main Results

We follow the exact definitions of Szegedy (`arXiv:1506.06456v1`, §1, `main.tex` lines 123–149) and Gilmer–Koucký–Saks (`arXiv:1511.07729v1` / *Theory of Computing* 13(7), 2017):

- Fix a positive integer $n$ and write $[n] := \{1, 2, \dots, n\}$.
- An adversary Merlin chooses a permutation $\pi = (\pi_1, \pi_2, \dots, \pi_n)$ of $[n]$ and a bit $b \in \{0, 1\}$.
- Alice has a deterministic strategy $S : \{\text{partial permutations of } [n]\} \to \{0, 1\}$, and Bob has a deterministic strategy $T : \{0, 1\}^n \to 2^{[n]}$.
- In **Phase 1**, an array $A[1..n]$ is initially empty (each entry is $*$). For $i = 1, 2, \dots, n - 1$, Alice sets $A[\pi_i] := S(\pi_1, \dots, \pi_i) \in \{0, 1\}$. At step $n$, Merlin sets $A[\pi_n] := b$, yielding the completed vector $A_{\mathrm{final}} \in \{0, 1\}^n$.
- In **Phase 2**, Bob sees only $A_{\mathrm{final}}$ and outputs $T(A_{\mathrm{final}}) \subseteq [n]$. The pair $(S, T)$ is a **$(k, n)$ strategy** for the GKS communication game if:
  1. $\pi_n \in T(A_{\mathrm{final}})$ for every permutation $\pi$ of $[n]$ and every bit $b \in \{0, 1\}$; and
  2. $|T(\sigma)| \le k$ for every $\sigma \in \{0, 1\}^n$.
- A strategy $S$ is **order-oblivious** (`arXiv:1511.07729v1` §2.2) if $S(\pi_1, \dots, \pi_i)$ depends only on the current partial assignment $A \in \{0, 1, *\}^n$ before step $i$ and the queried coordinate $\pi_i$, and not on the arrival order of $\pi_1, \dots, \pi_{i-1}$.
- In the equivalent hypercube **Divider–Chooser game** (`arXiv:1506.06456v1` §3, `main.tex` lines 330–337), there is a $(k, n)$ strategy iff there is a subgraph $G$ of the $n$-dimensional hypercube $Q_n = K_2^{\square n}$ with maximum degree $\Delta(G) \le k$ such that Chooser wins the $(n-1)$-round game where Divider sequentially picks distinct coordinates $\pi_1, \dots, \pi_{n-1} \in [n]$, Chooser fixes $x_{\pi_i} \in \{0, 1\}$ at each step, and Chooser wins iff the two surviving vertices form an edge of $G$. Alice answering $0$ on the first $n - m$ steps corresponds to Chooser keeping $x_{\pi_i} = 0$ on the first $n - m$ rounds, restricting all edges of $G$ to the Hamming ball $B(0^n, m) := \{v \in \{0, 1\}^n : |v| \le m\}$.

Our main result is an explicit modular construction over $\mathbb{F}_p^*$ for any odd prime $p$.

**Theorem 1 (Modular $\mathbb{F}_p^*$ Zero-Prefix Strategy).**
*Let $p$ be an odd prime and let $n \ge m := 2p - 3$ be an integer. Set*
$$M := \max\!\left(2p - 3,\; \left\lceil \frac{n}{p - 1} \right\rceil\right).$$
*Then there exists an explicit, order-oblivious $(M, n)$ strategy $(S, T)$ for the GKS communication game with parameter $n$ in which Alice always answers $0$ in the first $n - (2p - 3)$ steps. Equivalently, there is an explicit bipartite subgraph $G \subseteq B(0^n, 2p - 3)$ of $Q_n$ with $\Delta(G) \le M$ on which Chooser wins the $(n-1)$-round Divider–Chooser game while fixing $x_{\pi_i} = 0$ in the first $n - (2p - 3)$ rounds.*

**Corollary 1 (Unconditional Explicit Resolution for All $n \ge 1$).**
*For every integer $n \ge 1$, there exists an explicit, order-oblivious $(2\lceil\sqrt{n}\rceil, n)$ strategy for the GKS communication game in which Alice always answers $0$ in the first $n - m$ steps, where $1 \le m \le \max(1, 2\lceil\sqrt{n}\rceil - 3) < 2\sqrt{n}$ (specifically $m = 1$ for $1 \le n \le 4$, and $m = 2p - 3 \le 2\lceil\sqrt{n}\rceil - 3 < n$ for $n \ge 5$, where $p$ is the smallest prime with $p > \lceil\lceil\sqrt{n}\rceil / 2\rceil$). In particular, Szegedy's Problem 2 has an affirmative answer.*

**Corollary 2 (Asymptotic $\sqrt{2}$ Constant).**
*For every integer $n \ge 8$, choosing $p_n$ to be the smallest prime satisfying $p_n \ge \lceil\sqrt{n/2}\rceil + 1$ gives $m_n := 2p_n - 3 < n$ and an explicit, order-oblivious $(M_n, n)$ strategy answering $0$ in the first $n - m_n$ steps, with*
$$m_n = (\sqrt{2} + o(1))\sqrt{n}, \qquad M_n = \max\!\left(2p_n - 3,\; \left\lceil \frac{n}{p_n - 1} \right\rceil\right) = (\sqrt{2} + o(1))\sqrt{n}.$$

---

## 2. Elementary Subset-Sum Lemmas over $\mathbb{F}_p^*$

Fix a prime $p$, and identify $\mathbb{F}_p := \mathbb{Z}/p\mathbb{Z} = \{0, 1, \dots, p - 1\}$ and $\mathbb{F}_p^* := \{1, 2, \dots, p - 1\}$. For a finite multiset $\mathcal{M}$ of elements of $\mathbb{F}_p^*$, write $m_r(\mathcal{M}) \ge 0$ for the multiplicity of $r \in \mathbb{F}_p^*$ in $\mathcal{M}$, and define its **subset-sum set** $\Sigma(\mathcal{M}) \subseteq \mathbb{F}_p$ recursively by:
- $\Sigma(\emptyset) := \{0\}$;
- for $\mathcal{M} = \mathcal{M}_0 \uplus \{h\}$ with $h \in \mathbb{F}_p^*$,
  $$\Sigma(\mathcal{M}) := \Sigma(\mathcal{M}_0) \cup \big(\Sigma(\mathcal{M}_0) + h\big),$$
  where addition is modulo $p$.

Equivalently,
$$\Sigma(\mathcal{M}) = \left\{\left(\sum_{r=1}^{p-1} z_r \cdot r\right) \bmod p \;:\; z_r \in \mathbb{Z},\; 0 \le z_r \le m_r(\mathcal{M}) \text{ for all } 1 \le r \le p - 1\right\}.$$

**Lemma 1 (Stepwise Growth of Subset Sums in $\mathbb{F}_p$).**
*Let $p$ be a prime and let $\mathcal{M}$ be a finite multiset of $L \ge 0$ elements in $\mathbb{F}_p^*$. Then*
$$|\Sigma(\mathcal{M})| \ge \min(p,\; L + 1).$$
*In particular, if $L \ge p - 1$, then $\Sigma(\mathcal{M}) = \mathbb{F}_p$.*

*Proof.* We induct on $L$. For $L = 0$, $\Sigma(\emptyset) = \{0\}$ has size $1 = \min(p, 1)$. For the inductive step, let $L \ge 1$ and write $\mathcal{M} = \mathcal{M}_0 \uplus \{h\}$ with $|\mathcal{M}_0| = L - 1$ and $h \in \mathbb{F}_p^*$. Set $A := \Sigma(\mathcal{M}_0)$, so $0 \in A$ and $|A| \ge \min(p, L)$ by the induction hypothesis.
- If $|A| = p$, then $\Sigma(\mathcal{M}) = A \cup (A + h) = \mathbb{F}_p$ has size $p \ge \min(p, L + 1)$.
- If $|A| < p$, suppose for contradiction that $A + h \subseteq A$. Since $A$ is finite and $x \mapsto (x + h) \bmod p$ is a bijection on $\mathbb{F}_p$, this forces $A + h = A$. Because $0 \in A$, induction gives $(j \cdot h) \bmod p \in A$ for every $j \in \{0, 1, \dots, p - 1\}$. As $p$ is prime and $h \in \{1, \dots, p - 1\}$, multiplication by $h$ modulo $p$ is a bijection on $\mathbb{F}_p$, so $A = \mathbb{F}_p$, contradicting $|A| < p$. Hence $(A + h) \setminus A \neq \emptyset$, so
  $$|\Sigma(\mathcal{M})| = |A \cup (A + h)| \ge |A| + 1 \ge \min(p, L) + 1 \ge \min(p, L + 1).$$
This completes the induction. $\square$

*(Remark: Lemma 1 is the elementary $|B| = 2$ case of the Cauchy–Davenport theorem, proved directly in four lines.)*

For any finite multiset $\mathcal{U}$ of elements of $\mathbb{F}_p^*$, define its **excess multiset** $\mathcal{U}'$ by setting
$$m_r(\mathcal{U}') := \max\big(0,\; m_r(\mathcal{U}) - 1\big) \qquad \text{for every } r \in \mathbb{F}_p^*.$$

**Lemma 2 (Excess-Multiset Coverage at Size $2p - 3$).**
*Let $p$ be an odd prime and let $\mathcal{U}$ be any multiset of size $|\mathcal{U}| = m := 2p - 3$ with elements in $\mathbb{F}_p^*$. Then*
$$\left(\sum_{g \in \mathcal{U}} g\right) \bmod p \;\in\; \Sigma(\mathcal{U}').$$

*Proof.* Let $d := |\{r \in \mathbb{F}_p^* : m_r(\mathcal{U}) \ge 1\}|$ be the number of distinct elements appearing in $\mathcal{U}$. Since $m = 2p - 3 \ge 3$ and $|\mathbb{F}_p^*| = p - 1$, we have $1 \le d \le p - 1$. The size of the excess multiset is
$$|\mathcal{U}'| = \sum_{\substack{r \in \mathbb{F}_p^* \\ m_r(\mathcal{U}) \ge 1}} \big(m_r(\mathcal{U}) - 1\big) = |\mathcal{U}| - d = 2p - 3 - d.$$
We consider two cases:
- **Case 1 ($d \le p - 2$):** Then $|\mathcal{U}'| = 2p - 3 - d \ge 2p - 3 - (p - 2) = p - 1$. By Lemma 1, $\Sigma(\mathcal{U}') = \mathbb{F}_p$, so $(\sum_{g \in \mathcal{U}} g) \bmod p \in \Sigma(\mathcal{U}')$.
- **Case 2 ($d = p - 1$):** Every $r \in \{1, \dots, p - 1\}$ appears at least once in $\mathcal{U}$, so $m_r(\mathcal{U}') = m_r(\mathcal{U}) - 1$ for all $1 \le r \le p - 1$. Taking the full sum of $\mathcal{U}'$ (i.e., $z_r = m_r(\mathcal{U}')$ for every $r$) gives an element of $\Sigma(\mathcal{U}')$ equal modulo $p$ to
  $$\sum_{r=1}^{p-1} \big(m_r(\mathcal{U}) - 1\big) r = \sum_{r=1}^{p-1} m_r(\mathcal{U}) r - \sum_{r=1}^{p-1} r = \sum_{g \in \mathcal{U}} g - \frac{(p - 1)p}{2}.$$
  Because $p$ is odd, $(p - 1)/2$ is an integer, so $\frac{(p-1)p}{2} \equiv 0 \pmod p$. Thus $(\sum_{g \in \mathcal{U}} g) \bmod p = (\sum_{h \in \mathcal{U}'} h) \bmod p \in \Sigma(\mathcal{U}')$. $\square$

*(Remark on sharpness and primality: The threshold $m = 2p - 3$ in Lemma 2 is exact for every odd prime $p \ge 5$: the multiset $\mathcal{U} = \{1^{p-1}, 2, 3, \dots, p - 2\}$ of size $2p - 4$ has $\mathcal{U}' = \{1^{p-2}\}$, so $\Sigma(\mathcal{U}') = \{0, 1, \dots, p - 2\}$, whereas $\sum_{g \in \mathcal{U}} g = (p - 1) + \frac{(p-2)(p-1)}{2} - 1 = \frac{(p-1)p}{2} - 1 \equiv p - 1 \pmod p \notin \Sigma(\mathcal{U}')$. Primality of $p$ is also essential: for composite modulus $q = 4$, the multiset $\mathcal{U} = \{1, 2, 2, 2, 2\}$ of size $2q - 3 = 5$ has $\mathcal{U}' = \{2, 2, 2\}$ and $\Sigma(\mathcal{U}') = \{0, 2\}$, which misses $\sum_{g \in \mathcal{U}} g = 9 \equiv 1 \pmod 4$.)*

---

## 3. Proof of Theorem 1

Fix an odd prime $p$ and an integer $n \ge m := 2p - 3$.

### 3.1. Coloring, Hypercube Subgraph $G$, and Bob's Strategy $T$

Define an explicit coloring $c : [n] \to \mathbb{F}_p^* = \{1, 2, \dots, p - 1\}$ by
$$c(j) := ((j - 1) \bmod (p - 1)) + 1 \qquad (j \in [n]).$$
For each $r \in \{1, \dots, p - 1\}$, let $B_r := \{j \in [n] : c(j) = r\}$. Because $j \mapsto c(j)$ cycles periodically through $1, 2, \dots, p - 1$, every color class has size
$$|B_r| \le \left\lceil \frac{n}{p - 1} \right\rceil \qquad (1 \le r \le p - 1).$$

For any binary vector $\sigma \in \{0, 1\}^n$, write $\mathrm{supp}(\sigma) := \{j \in [n] : \sigma_j = 1\}$, $|\sigma| := |\mathrm{supp}(\sigma)|$, and
$$\rho(\sigma) := \left(\sum_{j \in \mathrm{supp}(\sigma)} c(j)\right) \bmod p \;\in\; \{0, 1, \dots, p - 1\}.$$
Let $e_j \in \{0, 1\}^n$ denote the $j$-th standard basis vector and $\oplus$ denote bitwise XOR. Define the subgraph $G = (\{0, 1\}^n, E(G))$ of the $n$-dimensional hypercube $Q_n$ by
$$E(G) := \Big\{\{v, v \oplus e_j\} \;:\; v \in \{0, 1\}^n,\; |v| \le m - 1,\; v_j = 0,\; \rho(v) + c(j) \equiv 0 \pmod p\Big\}.$$
Every edge $\{v, u\} \in E(G)$ has $|v| \le m - 1$ and $|u| = |v| + 1 \le m$, so all edges of $G$ lie inside the Hamming ball $B(0^n, m)$. Furthermore, $\rho(u) \equiv \rho(v) + c(j) \equiv 0 \pmod p$ while $\rho(v) \equiv -c(j) \not\equiv 0 \pmod p$ (since $c(j) \in \mathbb{F}_p^*$), so $G$ is bipartite between $\{u \in B(0^n, m) : \rho(u) = 0\}$ and $\{v \in B(0^n, m - 1) : \rho(v) \neq 0\}$.

**Degree Bound ($\Delta(G) \le M$).** Let $\sigma \in \{0, 1\}^n$ be arbitrary.
1. If $|\sigma| > m$, then $\sigma$ has no incident edges in $G$, so $\deg_G(\sigma) = 0$.
2. If $|\sigma| \le m$ and $\rho(\sigma) = 0$:
   - For any $j \notin \mathrm{supp}(\sigma)$, we have $\rho(\sigma) + c(j) = c(j) \not\equiv 0 \pmod p$, so $\{\sigma, \sigma \oplus e_j\} \notin E(G)$.
   - For any $j \in \mathrm{supp}(\sigma)$, letting $v := \sigma \oplus e_j$ gives $|v| = |\sigma| - 1 \le m - 1$, $v_j = 0$, and $\rho(v) + c(j) \equiv \rho(\sigma) = 0 \pmod p$, so $\{v, \sigma\} \in E(G)$.
   Hence the incident edge directions at $\sigma$ are precisely $\mathrm{supp}(\sigma)$, giving $\deg_G(\sigma) = |\sigma| \le m$.
3. If $|\sigma| \le m$ and $\rho(\sigma) \neq 0$:
   - For any $j \in \mathrm{supp}(\sigma)$, letting $v := \sigma \oplus e_j$ gives $\rho(v) + c(j) \equiv \rho(\sigma) \not\equiv 0 \pmod p$, so $\{v, \sigma\} \notin E(G)$.
   - If $|\sigma| = m$, then $\sigma$ also cannot be the lower-weight endpoint of any edge in $E(G)$, so $\deg_G(\sigma) = 0$.
   - If $|\sigma| \le m - 1$, then for $j \notin \mathrm{supp}(\sigma)$ we have $\{\sigma, \sigma \oplus e_j\} \in E(G)$ iff $c(j) \equiv -\rho(\sigma) \pmod p$, i.e., $c(j) = p - \rho(\sigma) \in \{1, \dots, p - 1\}$. Hence the incident edge directions at $\sigma$ are precisely $B_{p - \rho(\sigma)} \setminus \mathrm{supp}(\sigma)$, giving $\deg_G(\sigma) \le |B_{p - \rho(\sigma)}| \le \lceil n / (p - 1) \rceil$.

Combining the three cases yields
$$\Delta(G) \le \max\!\left(m,\; \left\lceil \frac{n}{p - 1} \right\rceil\right) = M.$$

Define Bob's strategy $T : \{0, 1\}^n \to 2^{[n]}$ canonically as the neighborhood-direction set in $G$:
$$T(\sigma) := \{j \in [n] : \{\sigma, \sigma \oplus e_j\} \in E(G)\} = \begin{cases} \mathrm{supp}(\sigma) & \text{if } |\sigma| \le m \text{ and } \rho(\sigma) = 0, \\ B_{p - \rho(\sigma)} \setminus \mathrm{supp}(\sigma) & \text{if } |\sigma| \le m - 1 \text{ and } \rho(\sigma) \neq 0, \\ \emptyset & \text{otherwise.} \end{cases}$$
By the degree bound above, $|T(\sigma)| = \deg_G(\sigma) \le M$ for every $\sigma \in \{0, 1\}^n$.

### 3.2. Alice's Order-Oblivious Strategy $S$

For any partial assignment $A \in \{0, 1, *\}^n$, define the disjoint subsets
$$X(A) := \{\ell \in [n] : A[\ell] = 1\}, \qquad R(A) := \{\ell \in [n] : A[\ell] = *\}.$$
For any subset $W \subseteq [n]$, denote by $c(W)$ the multiset $\{c(\ell) : \ell \in W\}$ of elements of $\mathbb{F}_p^*$ (with multiplicity $m_r(c(W)) = |W \cap B_r|$), and by $c(W)'$ its excess multiset ($m_r(c(W)') = \max(0, |W \cap B_r| - 1)$). Define the modular state
$$Q(A) := \left(\sum_{\ell \in X(A)} c(\ell) + \sum_{\ell \in R(A)} c(\ell)\right) \bmod p \;\in\; \mathbb{F}_p.$$

Before step $i \in \{1, \dots, n - 1\}$, let $A^{(i-1)} \in \{0, 1, *\}^n$ be the current array (note $|R(A^{(i-1)})| = n - i + 1$) and let $j = \pi_i \in R(A^{(i-1)})$ be Merlin's queried index. Alice sets $A^{(i)}[j] := S(\pi_1, \dots, \pi_i)$ as follows:
1. **Zero prefix ($1 \le i \le n - m$, equivalently $|R(A^{(i-1)})| > m$):**
   $$A^{(i)}[j] := 0.$$
2. **Modular phase ($n - m + 1 \le i \le n - 1$, equivalently $2 \le |R(A^{(i-1)})| \le m$):** Set $R_{\mathrm{new}} := R(A^{(i-1)}) \setminus \{j\}$, and choose
   $$A^{(i)}[j] := \begin{cases} 1 & \text{if } Q(A^{(i-1)}) \in \Sigma\big(c(R_{\mathrm{new}})'\big), \\ 0 & \text{otherwise.} \end{cases}$$

Clearly Alice's move depends only on $(A^{(i-1)}, j)$, so $S$ is deterministic and **order-oblivious**, and Alice answers $0$ in every step $1 \le i \le n - m$.

### 3.3. Proof of Correctness

Let $\pi = (\pi_1, \dots, \pi_n)$ be any permutation of $[n]$ and $b \in \{0, 1\}$ be any bit. Let $A^{(t)} \in \{0, 1, *\}^n$ ($0 \le t \le n - 1$) be the array after $t$ steps of Phase 1.

**Claim.** *For every $t \in \{n - m, n - m + 1, \dots, n - 1\}$,*
$$Q(A^{(t)}) \;\in\; \Sigma\big(c(R(A^{(t)}))'\big).$$

*Proof of Claim.* We induct on $t$.
- **Base case ($t = n - m$):** Since Alice wrote $0$ in steps $1, \dots, n - m$, we have $X(A^{(n-m)}) = \emptyset$ and $|R(A^{(n-m)})| = m = 2p - 3$. Therefore
  $$Q(A^{(n-m)}) = \left(\sum_{\ell \in R(A^{(n-m)})} c(\ell)\right) \bmod p.$$
  Applying Lemma 2 to the multiset $\mathcal{U} = c(R(A^{(n-m)}))$ of size $2p - 3$ yields $Q(A^{(n-m)}) \in \Sigma(c(R(A^{(n-m)}))')$.
- **Inductive step ($n - m + 1 \le i \le n - 1$):** Suppose $Q(A^{(i-1)}) \in \Sigma(c(R)')$, where $R := R(A^{(i-1)})$ and $X := X(A^{(i-1)})$. Let $j = \pi_i \in R$, $r := c(j) \in \mathbb{F}_p^*$, and $R_{\mathrm{new}} := R \setminus \{j\} = R(A^{(i)})$. Since $X \cap R = \emptyset$ and $j \in R$:
  - If $A^{(i)}[j] = 1$, then $Q(A^{(i-1)}) \in \Sigma(c(R_{\mathrm{new}})')$ by definition of the rule, and $X(A^{(i)}) = X \cup \{j\}$, $R(A^{(i)}) = R \setminus \{j\}$ give the same disjoint union $X(A^{(i)}) \cup R(A^{(i)}) = X \cup R$, so $Q(A^{(i)}) = Q(A^{(i-1)}) \in \Sigma(c(R_{\mathrm{new}})')$.
  - If $A^{(i)}[j] = 0$, then $Q(A^{(i-1)}) \notin \Sigma(c(R_{\mathrm{new}})')$, $X(A^{(i)}) = X$, and $R(A^{(i)}) = R \setminus \{j\}$, so
    $$Q(A^{(i)}) = \big(Q(A^{(i-1)}) - r\big) \bmod p.$$
    Because $j \in R$, we have $m_r(c(R)) \ge 1$. If $m_r(c(R)) = 1$, then $m_r(c(R_{\mathrm{new}})) = 0$, so $\max(0, m_r(c(R_{\mathrm{new}})) - 1) = 0 = \max(0, m_r(c(R)) - 1)$ and all other color multiplicities are unchanged, giving $c(R_{\mathrm{new}})' = c(R)'$ and hence $Q(A^{(i-1)}) \in \Sigma(c(R)') = \Sigma(c(R_{\mathrm{new}})')$, contradicting $A^{(i)}[j] = 0$.
    Therefore $m_r(c(R)) \ge 2$, which implies $m_r(c(R)') = m_r(c(R_{\mathrm{new}})') + 1$ while all other multiplicities agree; that is, $c(R)' = c(R_{\mathrm{new}})' \uplus \{r\}$. By definition of $\Sigma$,
    $$\Sigma\big(c(R)'\big) = \Sigma\big(c(R_{\mathrm{new}})'\big) \cup \Big(\Sigma\big(c(R_{\mathrm{new}})'\big) + r\Big).$$
    Since $Q(A^{(i-1)}) \in \Sigma(c(R)') \setminus \Sigma(c(R_{\mathrm{new}})')$, it follows that $Q(A^{(i-1)}) \in \Sigma(c(R_{\mathrm{new}})') + r$, and therefore $Q(A^{(i)}) = (Q(A^{(i-1)}) - r) \bmod p \in \Sigma(c(R_{\mathrm{new}})')$.

This completes the induction and proves the Claim. $\square$

**End of game and Bob's recovery.** At $t = n - 1$, the set of remaining positions is the singleton $R(A^{(n-1)}) = \{\pi_n\}$. Thus $c(\{\pi_n\})' = \emptyset$ and $\Sigma(c(\{\pi_n\})') = \{0\}$. By the Claim, $Q(A^{(n-1)}) = 0$. Letting $v \in \{0, 1\}^n$ be the indicator vector of $X(A^{(n-1)})$, we have:
- $v_{\pi_n} = 0$ (since $\pi_n \notin X(A^{(n-1)})$);
- $|v| = |X(A^{(n-1)})| \le m - 1$ (since Alice wrote $0$ on the first $n - m$ entries and $\pi_n$ is unassigned);
- $\rho(v) + c(\pi_n) \equiv \sum_{\ell \in X(A^{(n-1)})} c(\ell) + c(\pi_n) \equiv Q(A^{(n-1)}) = 0 \pmod p$.

Hence $\{v, v \oplus e_{\pi_n}\} \in E(G)$. When Merlin sets $A[\pi_n] := b \in \{0, 1\}$, the final array is $A_{\mathrm{final}} = v$ (if $b = 0$) or $A_{\mathrm{final}} = v \oplus e_{\pi_n}$ (if $b = 1$). In either case $\{A_{\mathrm{final}}, A_{\mathrm{final}} \oplus e_{\pi_n}\} = \{v, v \oplus e_{\pi_n}\} \in E(G)$, so $\pi_n \in T(A_{\mathrm{final}})$ and $|T(A_{\mathrm{final}})| \le M$.

In the Divider–Chooser formulation (`main.tex` lines 330–337), Chooser simply follows the same rule (keeping $x_{\pi_i} = A^{(i)}[\pi_i]$), guaranteeing that the first $n - m$ rounds fix $x_{\pi_i} = 0$ and the final pair of vertices is $\{v, v \oplus e_{\pi_n}\} \in E(G)$. This proves Theorem 1. $\square$

---

## 4. Proofs of Corollaries 1 and 2

### Proof of Corollary 1 (All $n \ge 1$)

Let $s := \lceil\sqrt{n}\rceil$, so $(s - 1)^2 < n \le s^2$.

- **Case $1 \le n \le 4$:** Use the trivial all-zero strategy: Alice always answers $0$ for all $1 \le i \le n - 1$ (so $m = 1$, giving $n - 1$ initial zeros), and Bob outputs $T(0^n) := [n]$, $T(e_j) := \{j\}$ for each $j \in [n]$, and $T(\sigma) := \emptyset$ for $|\sigma| \ge 2$. Clearly $\pi_n \in T(A_{\mathrm{final}})$ for all $(\pi, b)$, $m = 1 < 2\sqrt{n}$, and $\max_\sigma |T(\sigma)| = n \le 2\lceil\sqrt{n}\rceil$ (explicitly, $1 \le 2$, $2 \le 4$, $3 \le 4$, $4 \le 4$ for $n = 1, 2, 3, 4$).
- **Case $n \ge 5$:** Then $s = \lceil\sqrt{n}\rceil \ge 3$. Set $k := \lceil s / 2 \rceil \ge 2$. By Bertrand's postulate (Chebyshev, 1852), there exists a prime $p$ satisfying $k < p < 2k$. Then:
  1. $p \ge k + 1 \ge 3$, so $p$ is an odd prime.
  2. Since $k = \lceil s / 2 \rceil \le (s + 1)/2$, we have $2k - 1 \le s$, hence $p \le 2k - 1 \le s$. Therefore
     $$m := 2p - 3 \le 2s - 3 = 2\lceil\sqrt{n}\rceil - 3 < 2(\sqrt{n} + 1) - 3 = 2\sqrt{n} - 1 < 2\sqrt{n}.$$
  3. Since $n \ge (s - 1)^2 + 1 = s^2 - 2s + 2$, we have
     $$n - m \ge (s^2 - 2s + 2) - (2s - 3) = s^2 - 4s + 5 = (s - 2)^2 + 1 \ge 1,$$
     so $n > m$ and Theorem 1 applies.
  4. Since $p - 1 \ge k = \lceil s / 2 \rceil \ge s / 2$, we have $2(p - 1) \ge s$, and hence $n \le s^2 \le 2s(p - 1)$, which gives $\lceil n / (p - 1) \rceil \le 2s$.

  Applying Theorem 1 yields an explicit, order-oblivious $(M, n)$ strategy with cost
  $$M = \max\!\left(m,\; \left\lceil \frac{n}{p - 1} \right\rceil\right) \le \max(2s - 3,\; 2s) = 2s = 2\lceil\sqrt{n}\rceil,$$
  in which Alice answers $0$ on the first $n - m \ge n - 2\lceil\sqrt{n}\rceil + 3$ steps. $\square$

### Proof of Corollary 2 (Asymptotic $\sqrt{2}$ Constant)

For $n \ge 8$, set $t_n := \lceil\sqrt{n / 2}\rceil \ge 2$ and let $p_n$ be the smallest prime with $p_n \ge t_n + 1$. Then $p_n \ge 3$ is an odd prime. We verify $m_n := 2p_n - 3 < n$ for every $n \ge 8$:
- For $n = 8$: $t_8 = 2$, $p_8 = 3$, $m_8 = 3 < 8$.
- For $n \in \{9, 10\}$: $t_n = 3$, $p_n = 5$, $m_n = 7 < 9 \le n$.
- For $n \ge 11$: $t_n \ge 3$, so by Bertrand's postulate $p_n \le 2t_n - 1$. Using $t_n < \sqrt{n / 2} + 1$, we get $m_n = 2p_n - 3 \le 4t_n - 5 < 2\sqrt{2n} - 1 < n$ (since $n - 2\sqrt{2n} + 1 = (\sqrt{n} - \sqrt{2})^2 - 1$ is strictly increasing for $n \ge 2$ and equals $(\sqrt{11} - \sqrt{2})^2 - 1 > 2.6 > 0$ at $n = 11$).

Thus Theorem 1 applies for every $n \ge 8$. Because $p_n - 1 \ge t_n \ge \sqrt{n / 2}$, we have $\lceil n / (p_n - 1) \rceil \le \lceil\sqrt{2n}\rceil$. By the Prime Number Theorem, consecutive primes satisfy $p_{r+1}/p_r \to 1$, so $p_n = (1 + o(1))\sqrt{n / 2}$, yielding $m_n = 2p_n - 3 = (\sqrt{2} + o(1))\sqrt{n}$ and $M_n = \max(m_n, \lceil n / (p_n - 1) \rceil) = (\sqrt{2} + o(1))\sqrt{n}$. $\square$

---

## 5. Relation to Prior Bounds, Verification, and Scope

- **Comparison with prior GKS constructions:**
  1. Gilmer–Koucký–Saks (`arXiv:1511.07729v1`, Theorem 12 `\label{thm:monotone}`, `main.tex` L652) proved that every *monotone* protocol has cost at least $\lfloor\sqrt{n}\rfloor$; our strategy is non-monotone (the modular target $Q(A)$ shifts dynamically) and achieves cost $O(\sqrt{n})$ (asymptotically $\sqrt{2n}$), fully consistent with their bound.
  2. Gilmer–Koucký–Saks (`arXiv:1511.07729v1`, Theorem 8 `\label{thm:construction}`, `main.tex` L425, L447) used nonzero vectors in $\mathbb{F}_2^{\lceil\log n\rceil}$ with a zero-prefix of length $n - \lceil\log^2(n)\rceil$ to obtain $3 + \lceil\log\log n\rceil$ conditional entropy, but fixing a static completion left worst-case degree $\Omega(n)$. By instead collapsing $[n]$ into $p - 1 = \Theta(\sqrt{n})$ nonzero classes in $\mathbb{F}_p^*$ and maintaining the adaptive excess-multiset invariant $Q(A) \in \Sigma(c(R)')$, every color present in $R$ retains a guaranteed non-zero copy for $\pi_n$, eliminating all high-degree collisions.
  3. Gilmer–Koucký–Saks (`arXiv:1511.07729v1`, Theorem 20 `\label{upper bound}`, `main.tex` L790) achieved cost $(1 - \varepsilon)\sqrt{n}$ with $n - k^2 \approx 0.2n$ initial zeros (leaving $k^2 \ge 0.8n$ non-zero steps), whereas Theorem 1 leaves only $O(\sqrt{n})$ non-zero steps.
- **Mechanical verification:** The pure-stdlib, exact-integer script `verify.py` (zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`, passing `.venv/bin/python -B -W error -u targets/szegedy-1506.06456-gks-zero-prefix/verify.py`) independently verifies:
  1. **Suite 1:** Exhaustive verification of Lemmas 1 and 2 across all multisets for $p \in \{3, 5, 7\}$ at $m = 2p - 3$ and $2p - 2$, exact sharpness at $m = 2p - 4$ for all odd primes $5 \le p \le 97$, and the composite-modulus obstruction at $q = 4$.
  2. **Suite 2:** Exhaustive simulation of all $n! \cdot 2$ Merlin strategies $(\pi, b)$, all $2^n$ Bob inputs, order-obliviousness, and the per-step invariant $Q(A) \in \Sigma(c(R)')$ for $n = 1..4$ and $(n, p, m) \in \{(5,3,3),(6,3,3),(7,3,3),(8,3,3),(8,5,7)\}$ ($173{,}040$ mod-$p$ plays).
  3. **Suite 3:** Explicit construction of $G \subseteq B(0^n, m)$, direct vertex-degree and bipartiteness verification, and independent bottom-up Divider–Chooser game DP over all $\binom{n}{m}$ subcubes $Q_U$ for $(n, p, m) \in \{(5,3,3),\dots,(10,3,3),(9,5,7)\}$.
  4. **Suite 4:** Exact integer verification of Corollary 1 for all $1 \le n \le 100{,}000$ and Corollary 2 for all $8 \le n \le 100{,}000$.
  5. **Suite 5:** Deterministic stress tests (including color-sorted adversarial permutations) of the order-oblivious protocol and per-step invariant up to $n = 2000$.
- **What is not established:** This proof settles Szegedy's Problem 2 unconditionally as stated (YES), but does not determine the optimal leading constant $c^*$ for $(c\sqrt{n}, n)$ strategies with $n - O(\sqrt{n})$ initial zeros (our construction yields $c \le \sqrt{2}$), nor whether $o(\sqrt{n})$ cost is achievable with an $n - O(\sqrt{n})$ zero prefix. Written proof and exact computation are not external peer review.
