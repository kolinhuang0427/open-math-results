# Resolution of the Tensor-Addition Open Question of Capelli, Durand, and Mengel (`arXiv:1209.4865v1`, §7)

## 1. Exact Primary-Source Statement and Definitions

### 1.1 Primary Source
- **Paper:** Florent Capelli, Arnaud Durand, and Stefan Mengel, *"The arithmetic complexity of tensor contractions"*, `arXiv:1209.4865v1` (`cs.CC`, 21 Sep 2012; conference version *STACS 2013*, LIPIcs Vol. 20, pp. 365–376; journal version *Theory of Computing Systems* 58(4), pp. 506–527, 2016).
- **Exact Quote (`article.tex`, §7 *Conclusion*, line 853):**

> Finally, for tensors there are other natural operations to perform on them like addition or tensor product. It is natural to ask, if adding such operations does change the complexity of the resulting polynomials. While it is straightforward to see that adding only tensor product as an operation does not increase the expressivity of $\{*\}$-formulas, we could so far not answer the corresponding question for addition. Therefore, we leave this as an open question.

### 1.2 Exact Definitions from `arXiv:1209.4865v1` (§2.1, §2.2, §6)
Let $\mathbb{K}$ be an arbitrary field and $X_1, \dots, X_q$ be indeterminates.

1. **Arithmetic circuits and $\mathrm{VP}$ (§2.1):** An *arithmetic circuit* $C$ is a directed acyclic graph (DAG) whose indegree-$0$ vertices (*inputs*) are labeled by elements of $\mathbb{K}$ or variables, and whose indegree-$2$ vertices (*computation gates*) are labeled by $+$ or $\times$, with a distinguished *output* gate. Its *size* $|C|$ is the number of vertices of its underlying DAG. A circuit $C$ is *multiplicatively disjoint* if for every $\times$-gate $u$ with children $u_1, u_2$, the subcircuits $C_{u_1}$ and $C_{u_2}$ rooted at $u_1$ and $u_2$ are vertex-disjoint. A family $(f_n)_{n \in \mathbb{N}}$ of polynomials belongs to $\mathrm{VP}$ if there exists a family $(C_n)_{n \in \mathbb{N}}$ of multiplicatively disjoint arithmetic circuits of size $|C_n| \le P(n)$ (for a polynomial $P$) computing $(f_n)$ (equivalently, polynomial-size arithmetic circuits computing polynomials of polynomially bounded degree, Remark 1 of `arXiv:1209.4865v1` / Malod–Portier 2008).

2. **Tensors (§2.2):** For positive integers $n_1, \dots, n_k$ ($k \ge 1$), a *$k$-dimensional tensor* $T$ of *order* $(n_1, \dots, n_k)$ is a mapping $T : [n_1] \times \dots \times [n_k] \to \mathbb{K}[X_1, \dots, X_q]$ (at input leaves, entries lie in $\mathbb{K} \cup \{X_1, \dots, X_q\}$), with *dimension* $\dim(T) = k$, *domain* $D(T) = [n_1] \times \dots \times [n_k]$, *size* $\|T\| = \prod_{r=1}^k n_r$, and *maximal order* $\maxorder(T) = \max_{r \in [k]} n_r$. We also admit $0$-dimensional tensors (*scalars*) of empty order $()$, with $D(T) = \{()\}$, $\|T\| = 1$, and $\maxorder(T) := 1$ by convention (which naturally arise when contracting two $1$-dimensional vectors).

3. **Operations:**
   - **Standard contraction $*$ (Definition 2):** For $T$ of order $(n_1, \dots, n_k)$ and $G$ of order $(m_1, \dots, m_l)$ with $k, l \ge 1$ and $n_k = m_1$, $T * G$ is the $(k + l - 2)$-dimensional tensor of order $(n_1, \dots, n_{k-1}, m_2, \dots, m_l)$ defined by
     $$(T * G)[\mathbf{e}_1, \mathbf{e}_2] = \sum_{r=1}^{n_k} T[\mathbf{e}_1, r]\, G[r, \mathbf{e}_2].$$
   - **Generalized contraction $*_{i,j}$ (Definition 19):** For $k, l \ge 1$, $1 \le i \le k$, $1 \le j \le l$, and $n_i = m_j$, $T *_{i,j} G$ is the $(k + l - 2)$-dimensional tensor of order $(n_1, \dots, n_{i-1}, n_{i+1}, \dots, n_k, m_1, \dots, m_{j-1}, m_{j+1}, \dots, m_l)$ defined by
     $$(T *_{i,j} G)[\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4] = \sum_{r=1}^{n_i} T[\mathbf{e}_1, r, \mathbf{e}_2]\, G[\mathbf{e}_3, r, \mathbf{e}_4].$$
     Note that $T * G = T *_{k, 1} G$.
   - **Entrywise tensor addition $+$:** For two tensors $T, G$ of identical order $(n_1, \dots, n_k)$ ($k \ge 0$), $T + G$ is the $k$-dimensional tensor of order $(n_1, \dots, n_k)$ defined by $(T + G)[\mathbf{e}] = T[\mathbf{e}] + G[\mathbf{e}]$ for all $\mathbf{e} \in D(T)$.
   - **Tensor product $\otimes$:** For $T$ of order $(n_1, \dots, n_k)$ and $G$ of order $(m_1, \dots, m_l)$, $T \otimes G$ is the $(k + l)$-dimensional tensor of order $(n_1, \dots, n_k, m_1, \dots, m_l)$ defined by $(T \otimes G)[\mathbf{e}_1, \mathbf{e}_2] = T[\mathbf{e}_1] G[\mathbf{e}_2]$.

4. **Tensor formulas and size (Definition 7):** For an operation set $\Omega \subseteq \{*, *_{i,j}, +, \otimes\}$, an *$\Omega$-formula* $F$ is a labeled, ordered, rooted binary tree whose leaves (*inputs*) are labeled by explicit tensors with entries in $\mathbb{K} \cup \{X_1, \dots, X_q\}$, and whose internal nodes are labeled by well-typed operations from $\Omega$. Its *size* is
   $$|F| := |\{v \in V(F) \mid v \text{ is an internal gate}\}| + \sum_{T : T \text{ input leaf of } F} \|T\|.$$
   Its *dimension* $\dim(F)$ is the dimension of the tensor computed at the root, its *maximal dimension* is $\maxdim(F) := \max_{v \in V(F)} \dim(T_v)$, and its *input dimension* is $\max_{v \text{ leaf}} \dim(T_v)$. Following `arXiv:1209.4865v1` (§2.2 line 310 & Theorem 17 line 690), a formula computes a scalar polynomial $f$ when its root tensor has a single entry of dimension $d_0 \in \{0, 1\}$ (i.e., either $0$-dimensional of order $()$, or $1$-dimensional of order $(1)$).

---

## 2. Main Result

We settle Capelli, Durand, and Mengel's open question completely: **adding entrywise tensor addition $+$ (and/or generalized contraction $*_{i,j}$, and/or tensor product $\otimes$) does not increase the expressive power of polynomial-size tensor-contraction formulas beyond $\mathrm{VP}$.**

### Theorem 1 (Main Theorem)
Let $\mathbb{K}$ be any field and $(f_n)_{n \in \mathbb{N}}$ a family of polynomials over $\mathbb{K}$. The following statements are equivalent:
1. $(f_n) \in \mathrm{VP}$.
2. $(f_n)$ is computed by a polynomial-size family of $\{*\}$-formulas of maximal dimension $3$.
3. $(f_n)$ is computed by a polynomial-size family of $\{*, +\}$-formulas (with unbounded input and intermediate dimensions).
4. $(f_n)$ is computed by a polynomial-size family of $\{*_{i,j}, +\}$-formulas (with unbounded input and intermediate dimensions).
5. $(f_n)$ is computed by a polynomial-size family of $\{*_{i,j}, +, \otimes\}$-formulas over tensors of dimension $\ge 1$ (and also allowing $0$-dimensional scalar leaves/products; see Remark 2.1).

Quantitatively, every $\{*, +\}$-formula or $\{*_{i,j}, +\}$-formula $F$ of size $s = |F|$ computing a scalar polynomial $f$ (output dimension $d_0 \in \{0, 1\}$) is equivalent to a **multiplicatively disjoint** arithmetic circuit $\Phi$ of size
$$|\Phi| \le 2 s^4 (2 s^4 + 1) \le 6 s^8.$$
Moreover, if $F$ already has constant input dimension $\le p$ (for $p \ge 3$) and $g_0$ internal gates, then $|\Phi| \le 2 N^{p+1}(2 g_0^2 + 1) \le 2 s^{p+3}$, where $N = \max(1, \max_{T \text{ input}} \maxorder(T)) \le s$.

### Proof Overview and Key Structural Insight
Why did Capelli, Durand, and Mengel's method for $\{*\}$-formulas stall when $+$ was added? In `arXiv:1209.4865v1` (Lemma 15 & Proposition 16), every $\{*\}$-formula is transformed into a size-preserving, totally tame $\{*\}$-**formula** (a tree) by pushing vector contractions ($\dim(E) = 1$) down through associativity. With $+$-gates, distributivity
$$(A + B) * E = (A * E) + (B * E)$$
duplicates $E$ into both summands. Staying within *formulas* (trees) causes an exponential $2^d$-fold blow-up across nested $+$-trees of depth $d$ (verified explicitly in `verify.py` Suite 3A).

Our key insight is to relax the intermediate target from a *tensor formula* (tree) to a **multiplicatively disjoint tensor circuit (DAG)** while preserving a sharp structural invariant ($\mathcal{I}_p$, Section 5):
1. **Total tameness:** every node $u$ reaches only nodes of dimension $\le \max(\dim(u), p)$ (where $p = 3$ after input-dimension reduction).
2. **Tree of large vertices:** only *small* vertices ($\dim \le p$) are ever shared (fanout $> 1$); every *large* vertex ($\dim > p$) has out-degree at most $1$.
3. **Multiplicative disjointness:** every contraction gate $a *_{i,j} b$ has vertex-disjoint child sub-DAGs $V(\mathcal{D}_a) \cap V(\mathcal{D}_b) = \emptyset$.

When pushing a small vector $E$ ($\dim(E) = 1 \le p$) down through a large $+$-gate $A + B$, both recursive calls share the *single* existing pointer to $E$ (never copying $E$'s sub-DAG), while the large vertices of $A$ and $B$ remain disjoint trees and are combined by a $+$-gate (so multiplicative disjointness is never violated!). Each vector contraction allocates at most $2 L(\mathcal{D}_x) + 1$ fresh vertices and never increases the number $L(\mathcal{D}_x)$ of large vertices. At the scalar root ($d_0 \le 1 \le 3$), all large vertices have vanished ($\maxdim \le 3$), yielding a polynomial-size ($O(m^2)$) multiplicatively disjoint tensor DAG of maximal dimension $3$, which compiles entry-by-entry directly into a multiplicatively disjoint arithmetic circuit $\Phi$ of size $\mathrm{poly}(s)$.

---

## 3. Dimension Bounds, Input-Dimension Reduction, and $\otimes$-Elimination

Let $F$ be a $\{*_{i,j}, +\}$-formula (which includes $\{*, +\}$-formulas as the special case $i = \dim(\text{left}), j = 1$) of size $s = |F|$, with $g_0$ internal gates and $\ell_0$ input leaves, computing a tensor of dimension $d_0$. Since $F$ is a full binary tree, $\ell_0 = g_0 + 1$. Because every input tensor $T$ satisfies $\|T\| \ge 1$,
$$s = g_0 + \sum_{r=1}^{\ell_0} \|T_r\| \ge g_0 + \ell_0 = 2 g_0 + 1,$$
so $g_0 \le (s - 1)/2$, $\ell_0 \le (s + 1)/2$, and $L_{\max} := \max_{1 \le r \le \ell_0} \|T_r\| \le s - g_0 \le s$.

### Lemma 1 (Node Dimension Bound)
*For every node $v$ of a $\{*_{i,j}, +, \otimes\}$-formula $F$ with $g_0$ internal gates and root dimension $d_0$, we have $\dim(v) \le d_0 + g_0$. In particular, when $d_0 \in \{0, 1\}$, every leaf $T$ of $F$ satisfies $\dim(T) \le g_0 + 1$.*

**Proof.** Let $v = v_0, v_1, \dots, v_t = \mathrm{root}(F)$ be the unique path from $v$ to the root in the formula tree $F$; then $t \le g_0$. For each step $q \in \{0, \dots, t - 1\}$:
- If $v_{q+1}$ is a $+$-gate, then $\dim(v_{q+1}) = \dim(v_q)$.
- If $v_{q+1}$ is a $\otimes$-gate with sibling $w_q$, then $\dim(v_{q+1}) = \dim(v_q) + \dim(w_q) \ge \dim(v_q)$.
- If $v_{q+1}$ is a contraction gate ($*$ or $*_{i,j}$) with sibling $w_q$, then by Definition 2 / Definition 19 both children have dimension at least $1$, so $\dim(w_q) \ge 1$ and $\dim(v_{q+1}) = \dim(v_q) + \dim(w_q) - 2 \ge \dim(v_q) - 1$.

Thus $\dim(v_q) - \dim(v_{q+1}) \le 1$ for every $q$, giving $\dim(v_0) \le \dim(v_t) + t \le d_0 + g_0$. $\blacksquare$

### Lemma 2 (Reduction to Input Dimension $\le 3$)
*Let $T$ be an $r$-dimensional tensor ($r \ge 4$) of order $(n_1, \dots, n_r)$ with $L := \|T\| = \prod_{q=1}^r n_q \ge 1$. Then there is a $\{*\}$-formula $F_T$ computing $T$ with input dimension $3$, maximal input order $L$, exactly $r + 1$ contraction gates, $r + 2$ leaves, and total input size $2L + L^2 \sum_{q=1}^r n_q \le 2L + r L^3$.*

*Consequently, given any $\{*, +\}$-formula (resp. $\{*_{i,j}, +\}$-formula) $F$ of size $s = |F|$ with output dimension $d_0 \in \{0, 1\}$, replacing every leaf of dimension $> 3$ by $F_T$ yields an equivalent $\{*, +\}$-formula (resp. $\{*_{i,j}, +\}$-formula) $F'$ with:*
1. *input dimension $\le 3$,*
2. *maximal input order $N := \max\bigl(1, \max_{U \text{ leaf of } F'} \maxorder(U)\bigr) \le L_{\max} \le s$,*
3. *number of internal gates $m \le s^2$, and number of leaves $\ell = m + 1$.*

**Proof.** This follows Capelli–Durand–Mengel Proposition 18 (`arXiv:1209.4865v1`, Appendix A), while tightening the total-input-size accounting (each of the $r$ tensors $T_q$ has size $L^2 n_q \le L^3$, summing to $L^2 \sum_{q=1}^r n_q \le r L^3$). Choose a bijection $B : [L] \to [n_1] \times \dots \times [n_r]$ with coordinate projections $B_q : [L] \to [n_q]$. Define $3$-dimensional tensors $T_1, \dots, T_r$ of order $(L, n_q, L)$ by
$$T_1[a, k, b] = \begin{cases} T[B(a)] & \text{if } a = b \text{ and } B_1(a) = k, \\ 0 & \text{otherwise,} \end{cases}
\qquad
T_q[a, k, b] = \begin{cases} 1 & \text{if } a = b \text{ and } B_q(a) = k, \\ 0 & \text{otherwise} \end{cases} \quad (2 \le q \le r),$$
and the $1$-dimensional all-ones vector $E$ of order $(L)$. Set $P_1 := T_1$, $P_q := P_{q-1} * T_q$ for $2 \le q \le r$, and $F_T := (E * P_r) * E$. A direct induction on $q \in [r]$ yields that $P_q$ has order $(L, n_1, \dots, n_q, L)$ with
$$P_q[a, k_1, \dots, k_q, b] = \begin{cases} T[B(a)] & \text{if } a = b \text{ and } B_c(a) = k_c \text{ for all } 1 \le c \le q, \\ 0 & \text{otherwise.} \end{cases}$$
Contracting on the left with $E$ sums over $a \in [L]$, selecting $a = b$; contracting on the right with $E$ sums over $b \in [L]$, selecting the unique $b$ with $B(b) = (k_1, \dots, k_r)$ and returning $T[k_1, \dots, k_r]$. Since $n_q \le L$ for every $q$, $\maxorder(T_q) = L$ and $\maxorder(E) = L$; $F_T$ uses $(r - 1) + 2 = r + 1$ contraction gates and $r + 2$ leaves.

Now replace every leaf $T_u$ of $F$ having $r_u = \dim(T_u) \ge 4$ by $F_{T_u}$ to obtain $F'$.
- Every leaf of $F'$ has dimension $\le 3$ and maximal order $\le L_{\max} \le s$ (using $N = 1 \le s$ if all leaves have dimension $0$).
- If $g_0 \le 2$, then by Lemma 1 every leaf of $F$ has $\dim(T_u) \le 1 + g_0 \le 3$, so no leaf is replaced and $m = g_0 \le s^2$ (as $s \ge 2 g_0 + 1 \ge 1$).
- If $g_0 \ge 3$, then $s \ge 2 g_0 + 1 \ge 7$ (so $g_0 \le (s - 1)/2$). By Lemma 1, every replaced leaf adds $r_u + 1 \le g_0 + 2$ internal gates, so across at most $\ell_0 = g_0 + 1$ leaves:
  $$m \le g_0 + (g_0 + 1)(g_0 + 2) = g_0^2 + 4 g_0 + 2.$$
  Substituting $2 g_0 \le s - 1$ gives
  $$4 m \le (s - 1)^2 + 8(s - 1) + 8 = s^2 + 6 s + 1 < 4 s^2$$
  because $3 s^2 - 6 s - 1 = 3 s(s - 2) - 1 \ge 104 > 0$ for $s \ge 7$. Hence $m \le s^2$ for all $s \ge 1$. $\blacksquare$

### Lemma 2b (Elimination of Tensor Product $\otimes$)
*Every $\{*, +, \otimes\}$-formula (resp. $\{*_{i,j}, +, \otimes\}$-formula) $F$ of size $s = |F|$ over tensors of dimension $\ge 1$ is equivalent to a $\{*, +\}$-formula (resp. $\{*_{i,j}, +\}$-formula) $\widetilde{F}$ of size $|\widetilde{F}| \le 2 s^3$.*

**Proof.** Every mode length occurring at any internal node of $F$ already occurs as a mode length of some input leaf of $F$ (neither $*$, $*_{i,j}$, $+$, nor $\otimes$ creates new mode lengths), so every mode length is at most $L_{\max} \le s$. For any two tensors $A$ of order $(n_1, \dots, n_k)$ ($k \ge 1$) and $B$ of order $(m_1, \dots, m_l)$ ($l \ge 1$), let $I_{n_k}$ be the $3$-dimensional tensor of order $(n_k, n_k, 1)$ with $I_{n_k}[a, b, 1] = \delta_{a, b}$ (size $n_k^2 \le s^2$), and let $J_{m_1}$ be the $3$-dimensional tensor of order $(1, m_1, m_1)$ with $J_{m_1}[1, c, d] = \delta_{c, d}$ (size $m_1^2 \le s^2$). Then
$$((A * I_{n_k}) * (J_{m_1} * B))[\mathbf{e}_1, b, c, \mathbf{e}_2]
= \left(\sum_{a=1}^{n_k} A[\mathbf{e}_1, a] \delta_{a, b}\right) \left(\sum_{d=1}^{m_1} \delta_{c, d} B[d, \mathbf{e}_2]\right)
= A[\mathbf{e}_1, b] B[c, \mathbf{e}_2]
= (A \otimes B)[\mathbf{e}_1, b, c, \mathbf{e}_2].$$
Replacing every $\otimes$-gate recursively by $(A * I_{n_k}) * (J_{m_1} * B)$ replaces $1$ gate with $3$ contraction gates (net $+2$ gates) and $2$ leaves of total size $n_k^2 + m_1^2 \le 2 s^2$. Since $F$ has $g_0 \le (s - 1)/2$ internal gates,
$$|\widetilde{F}| \le s + g_0 (2 s^2 + 2) \le s + (s - 1)(s^2 + 1) = s^3 - s^2 + 2 s - 1 \le 2 s^3. \quad \blacksquare$$

> **Remark 2.1 (Dimension-$0$ scalar multiplication in $\otimes$).** If $0$-dimensional tensors are also permitted as operands of $\otimes$ (i.e., scalar multiplication $c \cdot A$ or $A \cdot c$ with $\dim(c) = 0$), Lemma 4 and Proposition 6 extend directly by treating scalar multiplication as a multiplicative gate: since $\dim(c) = 0 \le p$, $c$ is small ($L(\mathcal{D}_c) = 0$), $\dim(c \cdot A) = \dim(A)$, $L(\mathcal{D}_{c \cdot A}) = 1 + L(\mathcal{D}_A)$ when $\dim(A) > p$, and $(c \cdot A) *_{l,1} E = c \cdot (A *_{l,1} E)$ allocates $1 + |V_{\mathrm{new}}(A)| \le 2 L(\mathcal{D}_{c \cdot A}) \le 2 L(\mathcal{D}_{c \cdot A}) + 1$ fresh vertices while preserving $\mathcal{I}_p$ (disjointness of $V(\mathcal{D}_c)$ from $V(\mathcal{D}_A) \cup V(\mathcal{D}_E)$ keeps $c \cdot A'$ multiplicatively disjoint). In Proposition 6, each scalar multiplication gate $u = c \cdot a$ uses $|D(u)| \le N^p$ arithmetic $\times$-gates.

---

## 4. Exact Vector-Contraction Identities for $*_{i,j}$ and $*$

### Lemma 3 (Vector-Contraction Identities and Distributivity)
1. *(Four-case $*_{i,j}$ vector pushdown.)* Let $A$ be a $k_1$-dimensional tensor ($k_1 \ge 2$), $B$ be a $k_2$-dimensional tensor ($k_2 \ge 2$), $1 \le i \le k_1$, $1 \le j \le k_2$ with matching mode lengths $n_i = m_j$, and let $E$ be a $1$-dimensional vector whose mode length matches the $l$-th mode of $A *_{i,j} B$ ($1 \le l \le k_1 + k_2 - 2$). Then:
   $$(A *_{i,j} B) *_{l, 1} E = \begin{cases}
   (A *_{l, 1} E) *_{i-1, j} B & \text{if } 1 \le l \le i - 1, \\[4pt]
   (A *_{l+1, 1} E) *_{i, j} B & \text{if } i \le l \le k_1 - 1, \\[4pt]
   A *_{i, j-1} (B *_{l - k_1 + 1, 1} E) & \text{if } k_1 \le l \le k_1 + j - 2, \\[4pt]
   A *_{i, j} (B *_{l - k_1 + 2, 1} E) & \text{if } k_1 + j - 1 \le l \le k_1 + k_2 - 2.
   \end{cases}$$
2. *(Vector contraction symmetry.)* For any $1$-dimensional vector $E$ and $k$-dimensional tensor $B$ ($k \ge 1$) with $E$'s order equal to $m_j$ ($1 \le j \le k$),
   $$E *_{1, j} B = B *_{j, 1} E.$$
3. *(Standard $*$ associativity with vectors.)* Specializing (1) to $i = k_1$, $j = 1$ gives $(A * B) * E = A * (B * E)$ (Case 4, $l = k_1 + k_2 - 2 \ge k_1$) and $E * (A * B) = (E * A) * B$ (Case 1, $l = 1 \le k_1 - 1$, using (2)).
4. *(Distributivity over $+$.)* For tensors $A, B$ of identical order $(n_1, \dots, n_k)$ ($k \ge 1$) and a $1$-dimensional vector $E$ of order $(n_l)$ ($1 \le l \le k$),
   $$(A + B) *_{l, 1} E = (A *_{l, 1} E) + (B *_{l, 1} E),$$
   and in particular $(A + B) * E = (A * E) + (B * E)$ and $E * (A + B) = (E * A) + (E * B)$.

*(Note: Cases 2 and 4 above correct two off-by-one typos in `arXiv:1209.4865v1`, Appendix B, Proposition 21, lines 931 and 933, which wrote $A *_{l,1} E$ instead of $A *_{l+1, 1} E$ for $i \le l < k_1$ and $B *_{l-k_1+1, 1} E$ instead of $B *_{l-k_1+2, 1} E$ for $l \ge k_1 + j - 1$; both typos and our corrected formulas are verified symbolically in `verify.py` Suite 1.)*

**Proof.** Let $A$ have order $(n_1, \dots, n_{k_1})$ and $B$ have order $(m_1, \dots, m_{k_2})$. By Definition 19, $X := A *_{i,j} B$ has order
$$(n_1, \dots, n_{i-1},\; n_{i+1}, \dots, n_{k_1},\; m_1, \dots, m_{j-1},\; m_{j+1}, \dots, m_{k_2}),$$
whose $l$-th mode is:
- mode $l$ of $A$ when $1 \le l \le i - 1$ (contracting it shifts $A$'s mode $i$ down to $i - 1$);
- mode $l + 1$ of $A$ when $i \le l \le k_1 - 1$ (contracting it lies strictly to the right of mode $i$, leaving $A$'s mode $i$ at position $i$);
- mode $l - k_1 + 1$ of $B$ when $k_1 \le l \le k_1 + j - 2$ (contracting it shifts $B$'s mode $j$ down to $j - 1$);
- mode $l - k_1 + 2$ of $B$ when $k_1 + j - 1 \le l \le k_1 + k_2 - 2$ (contracting it lies strictly to the right of mode $j$, leaving $B$'s mode $j$ at position $j$).

In every case, both sides have the exact same output order, and by finiteness of the sums, interchanging the summation over $r \in [n_i]$ and the summation over $q$ (the mode contracted with $E$) yields entrywise equality. For example, in Case 2 ($i \le l \le k_1 - 1$),
$$\begin{aligned}
((A *_{i,j} B) *_{l,1} E)[\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3, \mathbf{v}_1, \mathbf{v}_2]
&= \sum_{q=1}^{n_{l+1}} \left(\sum_{r=1}^{n_i} A[\mathbf{u}_1, r, \mathbf{u}_2, q, \mathbf{u}_3]\, B[\mathbf{v}_1, r, \mathbf{v}_2]\right) E[q] \\
&= \sum_{r=1}^{n_i} \left(\sum_{q=1}^{n_{l+1}} A[\mathbf{u}_1, r, \mathbf{u}_2, q, \mathbf{u}_3]\, E[q]\right) B[\mathbf{v}_1, r, \mathbf{v}_2] \\
&= ((A *_{l+1, 1} E) *_{i,j} B)[\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3, \mathbf{v}_1, \mathbf{v}_2],
\end{aligned}$$
where $|\mathbf{u}_1| = i - 1$, $|\mathbf{u}_2| = l - i$, $|\mathbf{u}_3| = k_1 - l - 1$, $|\mathbf{v}_1| = j - 1$, and $|\mathbf{v}_2| = k_2 - j$. Cases 1, 3, and 4 are identical up to the placement of $q$ and $r$.

For (2), since $\dim(E) = 1$, both $\mathbf{e}_1(E)$ and $\mathbf{e}_2(E)$ are empty tuples, so
$$(E *_{1, j} B)[\mathbf{v}_1, \mathbf{v}_2] = \sum_{r=1}^{m_j} E[r]\, B[\mathbf{v}_1, r, \mathbf{v}_2] = \sum_{r=1}^{m_j} B[\mathbf{v}_1, r, \mathbf{v}_2]\, E[r] = (B *_{j, 1} E)[\mathbf{v}_1, \mathbf{v}_2].$$
Parts (3) and (4) follow immediately from (1), (2), and linearity of finite sums. $\blacksquare$

---

## 5. Tensor Circuits, Invariant $\mathcal{I}_p$, and the Vector Pushdown Lemma

### 5.1 Tensor Circuits (DAGs) and Invariant $\mathcal{I}_p$
A *$\{*_{i,j}, +\}$-circuit* (resp. *$\{*, +\}$-circuit*) is a DAG $\mathcal{D}$ whose indegree-$0$ vertices (*leaves*) are labeled by explicit tensors (with entries in $\mathbb{K} \cup \{X_1, \dots, X_q\}$) and whose indegree-$2$ vertices (*internal gates*) have an ordered pair of children $(a, b)$ and are labeled by $+$ or $*_{i,j}$ (resp. $*$) respecting order compatibility. For any vertex $u \in V(\mathcal{D})$, let $\mathcal{D}_u$ denote the sub-DAG induced by all vertices reachable from $u$ (going from gates to their children), and let $T_u$ be the tensor computed at $u$.

Fix a threshold $p \ge 3$ (in our main proof, $p = 3$). Call a vertex $u \in V(\mathcal{D})$ **small** if $\dim(u) \le p$, and **large** if $\dim(u) > p$. For any vertex $u$, let
$$\mathrm{Large}(\mathcal{D}_u) := \{w \in V(\mathcal{D}_u) \mid \dim(w) > p\}, \qquad L(\mathcal{D}_u) := |\mathrm{Large}(\mathcal{D}_u)|.$$

**Definition (Invariant $\mathcal{I}_p$).** We say that a sub-DAG $\mathcal{D}_u$ satisfies **$\mathcal{I}_p(\mathcal{D}_u)$** if:
1. **(Total tameness):** For every $w \in V(\mathcal{D}_u)$ and every $z \in V(\mathcal{D}_w)$, $\dim(z) \le \max(\dim(w), p)$.
   *(Immediate consequences: (a) $\dim(w) \le p \iff \maxdim(\mathcal{D}_w) \le p \iff L(\mathcal{D}_w) = 0$; (b) if $w = a *_{i,j} b$ is large ($\dim(w) > p$), then $\dim(a) \le \dim(w) = \dim(a) + \dim(b) - 2$, whence $\dim(b) \ge 2$, and symmetrically $\dim(a) \ge 2$.)*
2. **(Tree of large vertices):** Every large vertex $w \in \mathrm{Large}(\mathcal{D}_u)$ has out-degree at most $1$ inside $\mathcal{D}_u$ (and $0$ if $w = u$). Equivalently, the subgraph of $\mathcal{D}_u$ induced by $\mathrm{Large}(\mathcal{D}_u)$ is a tree (possibly empty, if $\dim(u) \le p$) rooted at $u$; in particular, whenever $u$ is a large internal gate with children $a, b$, we have $\mathrm{Large}(\mathcal{D}_a) \cap \mathrm{Large}(\mathcal{D}_b) = \emptyset$ and
   $$L(\mathcal{D}_u) = 1 + L(\mathcal{D}_a) + L(\mathcal{D}_b).$$
3. **(Multiplicative disjointness):** For every contraction gate $w = a *_{i,j} b$ in $\mathcal{D}_u$, the sub-DAGs $\mathcal{D}_a$ and $\mathcal{D}_b$ are vertex-disjoint: $V(\mathcal{D}_a) \cap V(\mathcal{D}_b) = \emptyset$.

Our construction maintains a global append-only DAG pool $\mathcal{D}$: allocating a *fresh* gate adds a new vertex pointing to already-existing vertices, never mutating any existing vertex or sub-DAG.

### Lemma 4 (Vector Contraction Pushdown in Tensor DAGs)
*Fix $p \ge 3$, and assume all leaves in $\mathcal{D}$ have dimension $\le p$. Suppose $x, e \in V(\mathcal{D})$ satisfy:*
- *$\mathcal{I}_p(\mathcal{D}_x)$ and $\mathcal{I}_p(\mathcal{D}_e)$ hold;*
- *$\dim(e) = 1$ (so $\maxdim(\mathcal{D}_e) \le p$ and $L(\mathcal{D}_e) = 0$);*
- *$V(\mathcal{D}_x) \cap V(\mathcal{D}_e) = \emptyset$;*
- *$l \in \{1, \dots, \dim(x)\}$ with the $l$-th mode length of $x$ equal to the mode length of $e$.*

*Then there is a recursive procedure $\mathsf{ContractVec}(x, l, e)$ that allocates a set $V_{\mathrm{new}}$ of fresh vertices in $\mathcal{D}$ and returns a vertex $y \in V(\mathcal{D})$ such that:*
1. *$T_y = T_x *_{l, 1} T_e$;*
2. *$\mathcal{I}_p(\mathcal{D}_y)$ holds;*
3. *$L(\mathcal{D}_y) \le L(\mathcal{D}_x)$;*
4. *$V(\mathcal{D}_y) \subseteq V(\mathcal{D}_x) \cup V(\mathcal{D}_e) \cup V_{\mathrm{new}}$ and $|V_{\mathrm{new}}| \le 2 L(\mathcal{D}_x) + 1$.*

*Moreover, if $\mathcal{D}_x$ and $\mathcal{D}_e$ are $\{*, +\}$-circuits and either $l = \dim(x)$ (right contraction $T_x * T_e$) or $l = 1$ (left contraction $T_e * T_x$), then every fresh contraction gate allocated by $\mathsf{ContractVec}(x, l, e)$ is a standard $*$-gate.*

**Proof.** We proceed by induction on $L(\mathcal{D}_x) \ge 0$.

- **Case 0: $\dim(x) \le p$.**
  By $\mathcal{I}_p(\mathcal{D}_x)$, $\maxdim(\mathcal{D}_x) \le p$ and $L(\mathcal{D}_x) = 0$. Allocate one fresh contraction gate $y := x *_{l,1} e$ (in the pure $\{*, +\}$-case: $y := x * e$ if $l = \dim(x)$, or $y := e * x$ if $l = 1$, using Lemma 3(2)).
  - *(1)* $T_y = T_x *_{l,1} T_e$.
  - *(2)* Since $\dim(y) = \dim(x) - 1 < p$, $\maxdim(\mathcal{D}_x) \le p$, and $\maxdim(\mathcal{D}_e) \le p$, we have $\maxdim(\mathcal{D}_y) \le p$, so $\mathcal{D}_y$ is totally tame and $\mathrm{Large}(\mathcal{D}_y) = \emptyset$. Multiplicative disjointness holds because $\mathcal{D}_x$ and $\mathcal{D}_e$ are each multiplicatively disjoint and $V(\mathcal{D}_x) \cap V(\mathcal{D}_e) = \emptyset$.
  - *(3)–(4)* $L(\mathcal{D}_y) = 0 = L(\mathcal{D}_x)$ and $|V_{\mathrm{new}}| = 1 = 2 L(\mathcal{D}_x) + 1$.

Now assume $\dim(x) > p \ge 3$. Since every leaf has dimension $\le p$, $x$ is an internal gate (either contraction or $+$), so $L(\mathcal{D}_x) \ge 1$.

- **Case 1: $x = a *_{i, j} b$ with $\dim(x) > p \ge 3$.**
  Let $k_1 := \dim(a)$ and $k_2 := \dim(b)$. By consequence (b) of total tameness, $k_1 \ge 2$ and $k_2 \ge 2$. By multiplicative disjointness of $\mathcal{D}_x$ and disjointness of $V(\mathcal{D}_x)$ from $V(\mathcal{D}_e)$, the three vertex sets $V(\mathcal{D}_a), V(\mathcal{D}_b), V(\mathcal{D}_e)$ are **pairwise disjoint**. Both $\mathcal{D}_a$ and $\mathcal{D}_b$ satisfy $\mathcal{I}_p$, and by Condition 2 of $\mathcal{I}_p(\mathcal{D}_x)$,
  $$L(\mathcal{D}_x) = 1 + L(\mathcal{D}_a) + L(\mathcal{D}_b).$$

  - **Subcase 1.1: $l \ge k_1$.** (In the pure $\{*, +\}$-case with $l = \dim(x) = k_1 + k_2 - 2$, this holds automatically because $k_2 \ge 2$.) Define $(l', j') := (l - k_1 + 1, j - 1)$ if $l \le k_1 + j - 2$, and $(l', j') := (l - k_1 + 2, j)$ if $l \ge k_1 + j - 1$. By Lemma 3(1), $T_x *_{l,1} T_e = T_a *_{i, j'} (T_b *_{l', 1} T_e)$.
    - **Subcase 1.1a: $k_2 = 2$.** Then $2 \le p$, so $\maxdim(\mathcal{D}_b) \le p$ and $L(\mathcal{D}_b) = 0$; hence $L(\mathcal{D}_a) = L(\mathcal{D}_x) - 1$. Furthermore, $j' = 1$ in both branches (if $j = 1$ then $l = k_1 \ge k_1 + j - 1$ gives $j' = 1$; if $j = 2$ then $l = k_1 \le k_1 + j - 2$ gives $j' = 1$). Allocate one fresh gate $e' := b *_{l', 1} e$ (in the pure $\{*, +\}$-case: $i = k_1, j = 1, l = k_1, l' = 2$, so $e' = b * e$). Then $\dim(e') = 1$, $\maxdim(\mathcal{D}_{e'}) \le p$ (so $\mathcal{I}_p(\mathcal{D}_{e'})$ holds), and $V(\mathcal{D}_{e'}) = V(\mathcal{D}_b) \cup V(\mathcal{D}_e) \cup \{e'\}$ is disjoint from $V(\mathcal{D}_a)$. Since $L(\mathcal{D}_a) = L(\mathcal{D}_x) - 1 < L(\mathcal{D}_x)$, we recursively return $y := \mathsf{ContractVec}(a, i, e')$ (note $i = \dim(a)$ in the pure $\{*, +\}$-case). By the induction hypothesis:
      - *(1)* $T_y = T_a *_{i, 1} T_{e'} = T_a *_{i, j'} (T_b *_{l', 1} T_e) = T_x *_{l, 1} T_e$.
      - *(2)* $\mathcal{I}_p(\mathcal{D}_y)$ holds.
      - *(3)* $L(\mathcal{D}_y) \le L(\mathcal{D}_a) = L(\mathcal{D}_x) - 1 < L(\mathcal{D}_x)$.
      - *(4)* $V_{\mathrm{new}} = \{e'\} \cup V_{\mathrm{new}}(a)$ has size $\le 1 + (2 L(\mathcal{D}_a) + 1) = 2 L(\mathcal{D}_x) \le 2 L(\mathcal{D}_x) + 1$, and $V(\mathcal{D}_y) \subseteq V(\mathcal{D}_a) \cup V(\mathcal{D}_{e'}) \cup V_{\mathrm{new}}(a) \subseteq V(\mathcal{D}_x) \cup V(\mathcal{D}_e) \cup V_{\mathrm{new}}$.
    - **Subcase 1.1b: $k_2 \ge 3$.** Since $L(\mathcal{D}_b) \le L(\mathcal{D}_x) - 1 < L(\mathcal{D}_x)$ and $V(\mathcal{D}_b) \cap V(\mathcal{D}_e) = \emptyset$, recursively compute $b' := \mathsf{ContractVec}(b, l', e)$ (in the pure $\{*, +\}$-case: $l' = k_2 = \dim(b)$), allocating $V_{\mathrm{new}}(b)$ with $|V_{\mathrm{new}}(b)| \le 2 L(\mathcal{D}_b) + 1$. Then $\dim(b') = k_2 - 1 \ge 2$, $\mathcal{I}_p(\mathcal{D}_{b'})$ holds, $L(\mathcal{D}_{b'}) \le L(\mathcal{D}_b)$, and $V(\mathcal{D}_{b'}) \subseteq V(\mathcal{D}_b) \cup V(\mathcal{D}_e) \cup V_{\mathrm{new}}(b)$ is disjoint from $V(\mathcal{D}_a)$. Allocate one fresh gate $y := a *_{i, j'} b'$ (pure $\{*, +\}$-case: $y := a * b'$).
      - *(1)* $T_y = T_a *_{i, j'} T_{b'} = T_x *_{l, 1} T_e$.
      - *(2)* Total tameness: $\dim(y) = k_1 + \dim(b') - 2 = \dim(x) - 1 \ge p$; since $k_1 \ge 2$ and $\dim(b') \ge 2$, we have $\dim(y) \ge \max(k_1, \dim(b'))$, so by total tameness of $\mathcal{D}_a$ and $\mathcal{D}_{b'}$, every $z \in V(\mathcal{D}_y)$ has $\dim(z) \le \max(\dim(y), p)$. Tree of large vertices: if $\dim(y) = p$, then $\max(k_1, \dim(b')) \le p$, so $\mathrm{Large}(\mathcal{D}_a) = \mathrm{Large}(\mathcal{D}_{b'}) = \emptyset$ and $\mathrm{Large}(\mathcal{D}_y) = \emptyset$; if $\dim(y) > p$, then since $V(\mathcal{D}_a) \cap V(\mathcal{D}_{b'}) = \emptyset$, $\mathrm{Large}(\mathcal{D}_a)$ and $\mathrm{Large}(\mathcal{D}_{b'})$ are disjoint trees joined under the fresh root $y$. Multiplicative disjointness: $V(\mathcal{D}_a) \cap V(\mathcal{D}_{b'}) = \emptyset$, and both $\mathcal{D}_a, \mathcal{D}_{b'}$ are multiplicatively disjoint.
      - *(3)* $L(\mathcal{D}_y) \le 1 + L(\mathcal{D}_a) + L(\mathcal{D}_{b'}) \le 1 + L(\mathcal{D}_a) + L(\mathcal{D}_b) = L(\mathcal{D}_x)$.
      - *(4)* $|V_{\mathrm{new}}| = 1 + |V_{\mathrm{new}}(b)| \le 2 L(\mathcal{D}_b) + 2 \le 2(L(\mathcal{D}_x) - 1) + 2 = 2 L(\mathcal{D}_x) \le 2 L(\mathcal{D}_x) + 1$.

  - **Subcase 1.2: $l < k_1$.** (In the pure $\{*, +\}$-case with $l = 1$, this holds automatically because $k_1 \ge 2$.) Define $(l', i') := (l, i - 1)$ if $l < i$, and $(l', i') := (l + 1, i)$ if $i \le l \le k_1 - 1$. By Lemma 3(1), $T_x *_{l,1} T_e = (T_a *_{l', 1} T_e) *_{i', j} T_b$.
    - **Subcase 1.2a: $k_1 = 2$.** Symmetrically to Subcase 1.1a, $L(\mathcal{D}_a) = 0$, $L(\mathcal{D}_b) = L(\mathcal{D}_x) - 1$, and $i' = 1$. Allocate $e' := a *_{l', 1} e$ (pure $\{*, +\}$-case: $l = l' = 1, i = 2, j = 1$, so $e' := e * a$, using Lemma 3(2)). By Lemma 3(2), $T_{e'} *_{1, j} T_b = T_b *_{j, 1} T_{e'}$. Recursively return $y := \mathsf{ContractVec}(b, j, e')$ (pure $\{*, +\}$-case: $j = 1$, left contraction). Properties (1)–(4) hold symmetrically to Subcase 1.1a.
    - **Subcase 1.2b: $k_1 \ge 3$.** Recursively compute $a' := \mathsf{ContractVec}(a, l', e)$ (pure $\{*, +\}$-case: $l' = 1$) and allocate $y := a' *_{i', j} b$ (pure $\{*, +\}$-case: $y := a' * b$). Properties (1)–(4) hold symmetrically to Subcase 1.1b.

- **Case 2: $x = a + b$ with $\dim(x) > p \ge 3$.**
  Here $\dim(a) = \dim(b) = \dim(x) > p$, so $a$ and $b$ are both large. By Condition 2 of $\mathcal{I}_p(\mathcal{D}_x)$, $\mathrm{Large}(\mathcal{D}_a) \cap \mathrm{Large}(\mathcal{D}_b) = \emptyset$ and
  $$L(\mathcal{D}_x) = 1 + L(\mathcal{D}_a) + L(\mathcal{D}_b),$$
  so $L(\mathcal{D}_a) < L(\mathcal{D}_x)$ and $L(\mathcal{D}_b) < L(\mathcal{D}_x)$. Also $V(\mathcal{D}_a) \cap V(\mathcal{D}_e) = \emptyset$ and $V(\mathcal{D}_b) \cap V(\mathcal{D}_e) = \emptyset$. Recursively compute (sharing the *existing* vertex $e$, without duplicating $\mathcal{D}_e$):
  $$a' := \mathsf{ContractVec}(a, l, e), \qquad b' := \mathsf{ContractVec}(b, l, e),$$
  allocating disjoint fresh vertex sets $V_{\mathrm{new}}(a)$ and $V_{\mathrm{new}}(b)$, and then allocate one fresh addition gate $y := a' + b'$.
  - *(1)* By Lemma 3(4), $T_y = T_{a'} + T_{b'} = (T_a *_{l,1} T_e) + (T_b *_{l,1} T_e) = (T_a + T_b) *_{l,1} T_e = T_x *_{l,1} T_e$ (identical order).
  - *(2)* **Total tameness:** $\dim(a') = \dim(b') = \dim(y) = \dim(x) - 1 \ge p$. Since $\mathcal{D}_{a'}$ and $\mathcal{D}_{b'}$ are totally tame, $\maxdim(\mathcal{D}_{a'}) \le \max(\dim(y), p)$ and $\maxdim(\mathcal{D}_{b'}) \le \max(\dim(y), p)$, hence $\maxdim(\mathcal{D}_y) \le \max(\dim(y), p)$.
    **Tree of large vertices:** Because $L(\mathcal{D}_e) = 0$, the induction hypothesis gives
    $$\mathrm{Large}(\mathcal{D}_{a'}) \subseteq \mathrm{Large}(\mathcal{D}_a) \cup V_{\mathrm{new}}(a), \qquad
    \mathrm{Large}(\mathcal{D}_{b'}) \subseteq \mathrm{Large}(\mathcal{D}_b) \cup V_{\mathrm{new}}(b).$$
    Since $\mathrm{Large}(\mathcal{D}_a) \cap \mathrm{Large}(\mathcal{D}_b) = \emptyset$ and the fresh sets $V_{\mathrm{new}}(a), V_{\mathrm{new}}(b)$ are disjoint from each other and from all previously existing vertices, we have $\mathrm{Large}(\mathcal{D}_{a'}) \cap \mathrm{Large}(\mathcal{D}_{b'}) = \emptyset$! If $\dim(y) = p$, then $\dim(a') = \dim(b') = p$ and $\mathrm{Large}(\mathcal{D}_y) = \emptyset$; if $\dim(y) > p$, then $\mathrm{Large}(\mathcal{D}_{a'})$ and $\mathrm{Large}(\mathcal{D}_{b'})$ are disjoint trees joined under the fresh root $y$.
    **Multiplicative disjointness:** Every contraction gate of $\mathcal{D}_y$ lies in $\mathcal{D}_{a'}$ or in $\mathcal{D}_{b'}$ (as $y$ is a $+$-gate); both $\mathcal{D}_{a'}$ and $\mathcal{D}_{b'}$ are multiplicatively disjoint by the induction hypothesis, so $\mathcal{D}_y$ is multiplicatively disjoint.
  - *(3)* $L(\mathcal{D}_y) \le 1 + L(\mathcal{D}_{a'}) + L(\mathcal{D}_{b'}) \le 1 + L(\mathcal{D}_a) + L(\mathcal{D}_b) = L(\mathcal{D}_x)$.
  - *(4)* With $V_{\mathrm{new}} = \{y\} \cup V_{\mathrm{new}}(a) \cup V_{\mathrm{new}}(b)$:
    $$|V_{\mathrm{new}}| = 1 + |V_{\mathrm{new}}(a)| + |V_{\mathrm{new}}(b)| \le 1 + (2 L(\mathcal{D}_a) + 1) + (2 L(\mathcal{D}_b) + 1) = 2(L(\mathcal{D}_a) + L(\mathcal{D}_b)) + 3 = 2(L(\mathcal{D}_x) - 1) + 3 = 2 L(\mathcal{D}_x) + 1.$$

This completes the induction. $\blacksquare$

---

## 6. Bottom-Up Taming of Tensor Formulas into Bounded-Dimension Tensor Circuits

### Proposition 5 (Taming $\{*_{i,j}, +\}$-Formulas and $\{*, +\}$-Formulas)
*Let $p \ge 3$, and let $F'$ be a $\{*_{i,j}, +\}$-formula (resp. $\{*, +\}$-formula) with input dimension $\le p$, $m$ internal gates, $\ell = m + 1$ leaves, and output dimension $d_0$. Then there exists a rooted $\{*_{i,j}, +\}$-circuit (resp. $\{*, +\}$-circuit) $C = \mathcal{D}_r$ computing the same tensor as $F'$ such that:*
1. *$\mathcal{I}_p(C)$ holds (in particular, $C$ is totally tame and multiplicatively disjoint);*
2. *$L(C) \le m$ (and whenever $d_0 \le p$, we have $L(C) = 0$ and $\maxdim(C) \le p$);*
3. *$|V(C)| \le 2 m^2 + 1$.*

**Proof.** We construct $r(H) \in V(\mathcal{D})$ bottom-up for every subformula $H$ of $F'$ in a global pool $\mathcal{D}$, ensuring that disjoint subformulas $H_1, H_2$ of the tree $F'$ produce vertex-disjoint sub-DAGs $V(\mathcal{D}_{r(H_1)}) \cap V(\mathcal{D}_{r(H_2)}) = \emptyset$, and proving inductively that $\mathcal{I}_p(\mathcal{D}_{r(H)})$ holds and $L(\mathcal{D}_{r(H)}) \le g(H)$, where $g(H)$ is the number of internal gates of $H$.

- **Leaf ($g(H) = 0$):** Allocate a fresh leaf vertex $r(H)$ in $\mathcal{D}$ labeled by the input tensor of $H$ (dimension $\le p$). Then $\mathcal{I}_p$ holds, $L(\mathcal{D}_{r(H)}) = 0 = g(H)$, and $1$ vertex is allocated.
- **Addition $H = H_1 + H_2$:** Recursively build $r_1 = r(H_1)$ and $r_2 = r(H_2)$ (vertex-disjoint sub-DAGs!) and allocate one fresh $+$-gate $r(H) := r_1 + r_2$. Since $\dim(r(H)) = \dim(r_1) = \dim(r_2)$, total tameness, tree of large vertices, and multiplicative disjointness all hold. Moreover, $L(\mathcal{D}_{r(H)}) \le 1 + L(\mathcal{D}_{r_1}) + L(\mathcal{D}_{r_2}) \le 1 + g(H_1) + g(H_2) = g(H)$, and $1$ fresh vertex is allocated.
- **Contraction $H = H_1 *_{i, j} H_2$ (resp. $H_1 * H_2$):** Recursively build vertex-disjoint $r_1 = r(H_1)$ and $r_2 = r(H_2)$, with $k_1 = \dim(r_1) \ge 1$ and $k_2 = \dim(r_2) \ge 1$.
  - *If $k_1 \ge 2$ and $k_2 \ge 2$:* Allocate one fresh contraction gate $r(H) := r_1 *_{i, j} r_2$. Since $\dim(r(H)) = k_1 + k_2 - 2 \ge \max(k_1, k_2)$ and $V(\mathcal{D}_{r_1}) \cap V(\mathcal{D}_{r_2}) = \emptyset$, $\mathcal{I}_p(\mathcal{D}_{r(H)})$ holds, $L(\mathcal{D}_{r(H)}) \le 1 + L(\mathcal{D}_{r_1}) + L(\mathcal{D}_{r_2}) \le g(H)$, and $1$ fresh vertex is allocated.
  - *If $k_2 = 1$ (including $k_1 = k_2 = 1$):* Then necessarily $j = 1$. Call $r(H) := \mathsf{ContractVec}(r_1, i, r_2)$ (in the $\{*, +\}$-case, $i = k_1$, right contraction). By Lemma 4, $T_{r(H)} = T_{r_1} *_{i, 1} T_{r_2}$, $\mathcal{I}_p(\mathcal{D}_{r(H)})$ holds, $L(\mathcal{D}_{r(H)}) \le L(\mathcal{D}_{r_1}) \le g(H_1) \le g(H) - 1 < g(H)$, and at most $2 L(\mathcal{D}_{r_1}) + 1 \le 2 g(H_1) + 1$ fresh vertices are allocated.
  - *If $k_1 = 1$ and $k_2 \ge 2$:* Then necessarily $i = 1$, and by Lemma 3(2), $T_{r_1} *_{1, j} T_{r_2} = T_{r_2} *_{j, 1} T_{r_1}$. Call $r(H) := \mathsf{ContractVec}(r_2, j, r_1)$ (in the $\{*, +\}$-case, $j = 1$, left contraction). By Lemma 4, $\mathcal{I}_p(\mathcal{D}_{r(H)})$ holds, $L(\mathcal{D}_{r(H)}) \le L(\mathcal{D}_{r_2}) \le g(H_2) < g(H)$, and at most $2 L(\mathcal{D}_{r_2}) + 1 \le 2 g(H_2) + 1$ fresh vertices are allocated.

**Size bound:** If $m = 0$, $|V(C)| = 1 = 2 \cdot 0^2 + 1$. If $m \ge 1$, then at each of the $m$ internal gates $v$ of $F'$, every proper child subformula $H_c$ has $g(H_c) \le m - 1$, so the step at $v$ allocates at most $\max(1, 2(m - 1) + 1) = 2 m - 1$ fresh vertices. Including the $\ell = m + 1$ leaves, the total number of vertices ever allocated in $\mathcal{D}$ (hence also $|V(C)|$) satisfies
$$|V(C)| \le (m + 1) + m(2 m - 1) = 2 m^2 + 1.$$
Finally, when $d_0 \le p$, total tameness gives $\maxdim(C) \le \max(d_0, p) = p$ and $L(C) = 0$. $\blacksquare$

---

## 7. Compiling Bounded-Dimension Tensor Circuits to Multiplicatively Disjoint Arithmetic Circuits

### Proposition 6 (Scalar Arithmetic Circuit Compilation)
*Let $C$ be a multiplicatively disjoint $\{*_{i,j}, +\}$-circuit with $\maxdim(C) \le p$ and maximal input order $N := \max(1, \max_{T \text{ leaf of } C} \maxorder(T))$. Then there exists a **multiplicatively disjoint** scalar arithmetic circuit $\Phi$ containing, for every vertex $u \in V(C)$ and every index $\mathbf{e} \in D(u)$, a gate $\Phi[u, \mathbf{e}]$ computing $T_u[\mathbf{e}]$, of size*
$$|\Phi| \le 2 N^{p + 1} |V(C)|.$$

**Proof.** First observe by induction in topological order on $C$ that every mode length of every vertex $u \in V(C)$ is at most $N$: leaves satisfy this by definition, $+$-gates preserve the order, and contraction gates retain a subset of their children's modes (and contract along a mode of length $n_i \le N$). Consequently, every vertex $u \in V(C)$ has $|D(u)| = \prod_{q=1}^{\dim(u)} n_{u, q} \le N^{\dim(u)} \le N^p$ entries (as $N \ge 1$ and $\dim(u) \le p$).

Process the vertices $u \in V(C)$ in topological order (children before parents), creating a disjoint block $B_u$ of scalar gates in $\Phi$:
- If $u$ is a leaf labeled by tensor $T$: for each $\mathbf{e} \in D(u)$, add one input gate $\Phi[u, \mathbf{e}]$ labeled $T[\mathbf{e}]$. Thus $|B_u| = |D(u)| \le N^p \le 2 N^{p+1}$.
- If $u = a + b$: for each $\mathbf{e} \in D(u)$, add one arithmetic $+$-gate $\Phi[u, \mathbf{e}] := \Phi[a, \mathbf{e}] + \Phi[b, \mathbf{e}]$. Thus $|B_u| = |D(u)| \le N^p \le 2 N^{p+1}$.
- If $u = a *_{i, j} b$ contracting a mode of length $n_c \le N$: for each $\mathbf{e} = (\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4) \in D(u)$, add $n_c$ arithmetic $\times$-gates $p_{\mathbf{e}, r} := \Phi[a, (\mathbf{e}_1, r, \mathbf{e}_2)] \times \Phi[b, (\mathbf{e}_3, r, \mathbf{e}_4)]$ ($r \in [n_c]$) and $n_c - 1$ arithmetic $+$-gates summing them into $\Phi[u, \mathbf{e}]$ (for $n_c = 1$, set $\Phi[u, \mathbf{e}] := p_{\mathbf{e}, 1}$). Thus $|B_u| = |D(u)|(2 n_c - 1) \le N^p (2 N - 1) < 2 N^{p+1}$.

Summing over all $u \in V(C)$ yields $|\Phi| = \sum_{u \in V(C)} |B_u| \le 2 N^{p+1} |V(C)|$, and by induction $\Phi[u, \mathbf{e}]$ computes $T_u[\mathbf{e}]$ identically.

**Proof of multiplicative disjointness of $\Phi$:** Define the projection $\pi : V(\Phi) \to V(C)$ sending every scalar gate $z \in B_u$ to $u$. Every directed edge $(z_1 \to z_2)$ in $\Phi$ satisfies either $\pi(z_1) = \pi(z_2)$ (internal $+$-tree edges inside a block $B_u$) or $(\pi(z_1) \to \pi(z_2))$ is an edge of $C$ (from child to parent). Hence, for every gate $z \in B_v$, every gate $z'$ in the subcircuit $\Phi_z$ rooted at $z$ satisfies $\pi(z') \in V(C_v)$. Now let $p_{\mathbf{e}, r}$ be any arithmetic $\times$-gate in $\Phi$. It lies in $B_u$ for some contraction gate $u = a *_{i, j} b$ of $C$, and its children $z_L \in B_a$ and $z_R \in B_b$ satisfy
$$\pi\bigl(V(\Phi_{z_L})\bigr) \subseteq V(C_a), \qquad \pi\bigl(V(\Phi_{z_R})\bigr) \subseteq V(C_b).$$
Because $C$ is multiplicatively disjoint, $V(C_a) \cap V(C_b) = \emptyset$, so $\pi(V(\Phi_{z_L})) \cap \pi(V(\Phi_{z_R})) = \emptyset$, which implies $V(\Phi_{z_L}) \cap V(\Phi_{z_R}) = \emptyset$. Therefore $\Phi$ is multiplicatively disjoint. $\blacksquare$

---

## 8. Proof of Theorem 1 and Remarks

**Proof of Theorem 1.**
- $(1) \implies (2)$ is Theorem 8 of Capelli–Durand–Mengel (`arXiv:1209.4865v1`, §3).
- $(2) \implies (3) \implies (4) \implies (5)$ are immediate inclusions of formula classes.
- $(5) \implies (4)$ holds by Lemma 2b (with $|\widetilde{F}| \le 2 s^3$; and for dim-$0$ scalar products by Remark 2.1).
- $(4) \implies (1)$: Given a $\{*_{i,j}, +\}$-formula (in particular, any $\{*, +\}$-formula) $F$ of size $s = |F|$ computing a scalar polynomial $f$ ($d_0 \in \{0, 1\}$):
  1. By Lemma 2, $F$ converts to an equivalent formula $F'$ of input dimension $\le 3$, maximal input order $N \le s$, and $m \le s^2$ internal gates.
  2. By Proposition 5 (with $p = 3$, since $d_0 \le 1 \le 3$), $F'$ compiles to an equivalent multiplicatively disjoint tensor circuit $C$ with $\maxdim(C) \le 3$ and $|V(C)| \le 2 m^2 + 1 \le 2 s^4 + 1$.
  3. By Proposition 6 (with $p = 3$), $C$ compiles to a multiplicatively disjoint scalar arithmetic circuit $\Phi$ whose root entry gate computes $f$ and whose size satisfies
     $$|\Phi| \le 2 N^4 |V(C)| \le 2 s^4 (2 s^4 + 1) = 4 s^8 + 2 s^4 \le 6 s^8.$$
  (If $F$ already had constant input dimension $\le p$ with $p \ge 3$, we skip Step 1, giving $m = g_0 \le (s - 1)/2$, $2 g_0^2 + 1 \le s^2$, and $|\Phi| \le 2 N^{p+1} (2 g_0^2 + 1) \le 2 s^{p+3}$.)

Hence every polynomial-size family of $\{*_{i,j}, +, \otimes\}$-formulas (and in particular $\{*, +\}$-formulas) computes a polynomial family in $\mathrm{VP}$. $\blacksquare$

### Remarks
1. **Arbitrary commutative semirings:** The upper bound $(4) \implies (1)$ (Lemmas 1–4 and Propositions 5–6) uses only associativity, commutativity, and distributivity of $+$ and $\times$ with identities $0, 1$—no subtraction or division—and therefore holds verbatim over every commutative semiring (and every field $\mathbb{K}$ of any characteristic).
2. **Extracting any single entry of higher-dimensional outputs:** If a polynomial-size $\{*_{i,j}, +\}$-formula $F$ outputs a $d_0$-dimensional tensor of order $(n_1, \dots, n_{d_0})$ (with $d_0 \le \mathrm{poly}(s)$) and one wishes to compute a specified entry $F[e_1, \dots, e_{d_0}]$, contracting on the right with the $d_0$ standard basis vectors $\delta_{e_{d_0}}, \dots, \delta_{e_1}$ yields a $0$-dimensional scalar formula of size $s + d_0 + \sum_{q=1}^{d_0} n_q = \mathrm{poly}(s)$, which lies in $\mathrm{VP}$ by Theorem 1.
3. **Why Kronecker-matrix formulas (Damm–Holzer–McKenzie 2002; Malod 2007) differ:** In matrix-Kronecker formulas without tameness, multiplying two $(2^n \times 2^n)$ matrices $(A_1 \otimes \dots \otimes A_n) \cdot (B_1 \otimes \dots \otimes B_n)$ contracts *all $n$ indices simultaneously* in a single gate, enabling $\mathrm{VNP}$ / $\#\mathrm{P}$ computations. In Capelli–Durand–Mengel's tensor algebra, $*$ and $*_{i,j}$ contract only *one* mode per gate, so reducing dimension requires sequential vector contractions, which distribute over $+$-gates into a bounded-dimension multiplicatively disjoint DAG without exponential blow-up.

---

## 9. Mechanical Verification and Status

- **Exact verification script:** [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/capelli-1209.4865-tensor-addition-vp/verify.py) (zero floats, zero true-division `ast.Div`, zero forbidden imports; exact multivariate polynomials over $\mathbb{Z}[X_0, X_1, \dots]$ and exact $\mathbb{Z}$ tensors).
- **What is verified mechanically:**
  - *Suite 1:* Exhaustive symbolic verification of all $360$ four-case $*_{i,j}$ identities (Lemma 3) for $k_1, k_2 \in \{2, 3, 4\}$, vector symmetry, distributivity, and concrete counterexamples to the two off-by-one typos in `arXiv:1209.4865v1` Proposition 21 (lines 931 and 933).
  - *Suite 2:* Exact symbolic verification of input-dimension reduction (Lemma 2) on $14$ high-dimensional tensors ($r = 4, 5, 6$, including unit-length modes).
  - *Suite 3:* End-to-end execution of Lemmas 1–4 and Propositions 5–6 on adversarial formulas (exponential naive-tree-blowup $+$-trees of depth $1 \dots 4$, dim-$8$ chained additions with matrices, dim-$1$ order-$(1)$ outputs, dim-$0$ scalar sums, high-dim input leaves, all-branch $*_{i,j}$ symbolic formulas, and $\{*, +, \otimes\}$ elimination), verifying exact symbolic equality, Invariant $\mathcal{I}_3$ at every recursive step, multiplicative disjointness of both the tensor DAG $C$ and scalar circuit $\Phi$, and all explicit size bounds.
  - *Suite 4:* $120$ deterministic high-dimensional stress formulas ($60$ $\{*, +\}$ and $60$ $\{*_{i,j}, +\}$; $30$ full symbolic $\mathbb{Z}[X]$ and $90$ deep exact $\mathbb{Z}$ up to intermediate dimension $\ge 7$).
  - *Suite 5:* Self-AST audit confirming zero floats, zero `ast.Div`, and zero forbidden imports.
- **Label & caveats:** Written proof with exact computational verification of all key lemmas, invariants, and constructive reductions; not yet independently audited, Lean-formalized, or externally peer-reviewed.
