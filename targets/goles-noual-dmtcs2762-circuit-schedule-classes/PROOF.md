# Exact Sizes, Polynomial-Time Computation, and Sharp Lower Bound for Equivalence Classes of Block-Sequential Update Schedules on Boolean Automata Circuits

**Target:** Éric Goles and Mathilde Noual, *"Block-sequential update schedules and Boolean automata circuits,"* *Automata 2010 — 16th Intl. Workshop on CA and DCS*, *DMTCS* proc. AL, 2010, pp. 41–50, Section 4 (Conclusion), p. 48:
> *"What are the sizes of the equivalence classes of block-sequential update schedules that yield the same dynamics?"*

**Status:** Proved (complete characterization for all $n \ge 1$ and all $S \subsetneq \mathbb{Z}/n\mathbb{Z}$).

---

## 1. Definitions and Equivalence Relation

Let $n \ge 1$ and identify the vertex set of the directed circuit $C_n = (V, A)$ with $V = \mathbb{Z}/n\mathbb{Z} = \{0, 1, \dots, n-1\}$ and arcs $A = \{(i, i+1) : i \in \mathbb{Z}/n\mathbb{Z}\}$ (addition modulo $n$).

A **block-sequential update schedule** of $C_n$ is a function $s : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, n-1\}$ with no waiting periods, i.e., a surjection $s : \mathbb{Z}/n\mathbb{Z} \twoheadrightarrow \{0, \dots, r-1\}$ for some integer $1 \le r \le n$ (the number of sequential blocks). Its **set of inversions** is
$$\operatorname{inv}(s) = \{(i, i+1) \in A : s(i) < s(i+1)\},$$
which we identify with the subset $S = \{i \in \mathbb{Z}/n\mathbb{Z} : s(i) < s(i+1)\} \subseteq \mathbb{Z}/n\mathbb{Z}$ and its characteristic word $w = (w_0, \dots, w_{n-1}) \in \{0, 1\}^n$ where $w_i = 1$ iff $i \in S$ (and $w_i = 0$ iff $s(i) \ge s(i+1)$). Since a strict inequality cannot hold around the entire cycle, $S \subsetneq \mathbb{Z}/n\mathbb{Z}$ (equivalently $w \neq 1^n$), leaving $2^n - 1$ distinct subsets.

By Proposition 3.1(i) and Proposition 3.2(i) of Goles and Noual (2010), two block-sequential update schedules $s, s'$ induce identical dynamics on a Boolean automata circuit $C = (C_n, F)$ if and only if $\operatorname{inv}(s) = \operatorname{inv}(s')$. Write $[S]$ for the equivalence class of all block-sequential update schedules $s$ with $\operatorname{inv}(s) = S$, and let
$$S_r(S) = \bigl|\{s \in [S] : |\operatorname{im}(s)| = r\}\bigr| \qquad (1 \le r \le n),$$
so that $|[S]| = \sum_{r=1}^n S_r(S)$. Note that for $n = 1$ the unique schedule is $s(0) = 0$ with $S = \emptyset$ and $|[\emptyset]| = 1$. Throughout the theorems below we assume $n \ge 2$ (and state $n = 1$ separately where applicable).

For a fixed $S \subsetneq \mathbb{Z}/n\mathbb{Z}$ and integer $j \ge 1$, let $E_j(S)$ denote the number of all (not necessarily surjective) maps $f : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, j-1\}$ satisfying
$$f(i) < f(i+1) \ \text{for all } i \in S, \qquad f(i) \ge f(i+1) \ \text{for all } i \in \mathbb{Z}/n\mathbb{Z} \setminus S.$$
Define the integer weights
$$w_{n,j} = \sum_{r=j}^n (-1)^{r-j} \binom{r}{j} \qquad (1 \le j \le n).$$

---

## 2. Main Results

### Lemma 1 (Weights and Surjectivity Inversion)
For every $n \ge 1$ and every $S \subsetneq \mathbb{Z}/n\mathbb{Z}$:
1. $S_r(S) = \sum_{j=1}^r (-1)^{r-j} \binom{r}{j} E_j(S)$ for all $1 \le r \le n$.
2. $|[S]| = \sum_{j=1}^n w_{n,j} E_j(S)$.
3. (Symmetries) Both $S_r(S)$ and $|[S]|$ are invariant under cyclic shifts $S \mapsto \{i + c \bmod n : i \in S\}$ and under reversal $S \mapsto S^{\mathrm{rev}} = \{-i - 1 \bmod n : i \in S\}$.

**Proof.**
1. Every map $f : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, j-1\}$ counted by $E_j(S)$ has an image $I = \operatorname{im}(f) \subseteq \{0, \dots, j-1\}$ of some size $t \in \{1, \dots, \min(j, n)\}$. Composing $f$ with the unique strictly increasing bijection $\phi : I \xrightarrow{\sim} \{0, \dots, t-1\}$ preserves both $<$ and $\ge$, so $\phi \circ f$ is counted by $S_t(S)$. Conversely, each pair $(I, s)$ with $I \in \binom{\{0,\dots,j-1\}}{t}$ and $s \in \mathcal{S}_t(S)$ determines a unique $f = \phi_I^{-1} \circ s$ counted by $E_j(S)$. Thus
   $$E_j(S) = \sum_{t=1}^j \binom{j}{t} S_t(S) \qquad (1 \le j \le n),$$
   with the convention $S_t(S) = 0$ for $t > n$. Applying binomial inversion,
   $$\sum_{j=1}^r (-1)^{r-j} \binom{r}{j} E_j(S) = \sum_{t=1}^r S_t(S) \sum_{j=t}^r (-1)^{r-j} \binom{r}{j}\binom{j}{t} = \sum_{t=1}^r \binom{r}{t} S_t(S) \sum_{m=0}^{r-t} (-1)^{r-t-m} \binom{r-t}{m} = S_r(S),$$
   using $\binom{r}{j}\binom{j}{t} = \binom{r}{t}\binom{r-t}{j-t}$ and $(1-1)^{r-t} = \delta_{r,t}$.
2. Sum (1) over $r = 1, \dots, n$ and exchange the order of summation:
   $$|[S]| = \sum_{r=1}^n \sum_{j=1}^r (-1)^{r-j} \binom{r}{j} E_j(S) = \sum_{j=1}^n \left(\sum_{r=j}^n (-1)^{r-j} \binom{r}{j}\right) E_j(S) = \sum_{j=1}^n w_{n,j} E_j(S).$$
3. Cyclic shift invariance is immediate from relabeling $\mathbb{Z}/n\mathbb{Z}$. For reversal, given $s \in \mathcal{S}_r(S)$, define $s'(i) = (r-1) - s(-i \bmod n)$. Then $s'$ is a surjection onto $\{0, \dots, r-1\}$, and for every $i \in \mathbb{Z}/n\mathbb{Z}$,
   $$s'(i) < s'(i+1) \iff s(-i) > s(-i-1) \iff s(-i-1) < s(-i) \iff (-i-1 \bmod n) \in S \iff i \in S^{\mathrm{rev}}.$$
   The map $s \mapsto s'$ is an involution giving a bijection between $\{s \in [S] : |\operatorname{im}(s)| = r\}$ and $\{s' \in [S^{\mathrm{rev}}] : |\operatorname{im}(s')| = r\}$. $\square$

---

### Theorem 1 (Exact Möbius / Path-Decomposition Formula)
For every $n \ge 1$ and every proper subset $S \subsetneq \mathbb{Z}/n\mathbb{Z}$,
$$|[S]| = \sum_{S \subseteq T \subsetneq \mathbb{Z}/n\mathbb{Z}} (-1)^{|T|-|S|} \sum_{j=1}^n w_{n,j} \prod_{t=1}^{n-|T|} \binom{j}{c_t(T)},$$
where $c_1(T), \dots, c_{n-|T|}(T)$ are the vertex counts of the directed path components of $(\mathbb{Z}/n\mathbb{Z}, \{(i, i+1) : i \in T\})$ (with $\binom{j}{c} = 0$ if $c > j$). In particular,
$$S_r(S) = \sum_{S \subseteq T \subsetneq \mathbb{Z}/n\mathbb{Z}} (-1)^{|T|-|S|} \sum_{j=1}^r (-1)^{r-j} \binom{r}{j} \prod_{t=1}^{n-|T|} \binom{j}{c_t(T)},$$
and $\sum_{S \subsetneq \mathbb{Z}/n\mathbb{Z}} |[S]| = F_n = \sum_{r=1}^n r!\,{n \brace r}$ is the $n$-th ordered Bell (Fubini) number.

**Proof.**
For any subset $T \subseteq \mathbb{Z}/n\mathbb{Z}$ and integer $j \ge 1$, let $F_j(T)$ be the number of maps $f : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, j-1\}$ satisfying $f(i) < f(i+1)$ for all $i \in T$ (with no constraint for $i \notin T$). If $T = \mathbb{Z}/n\mathbb{Z}$, no map satisfies strict inequality around the entire cycle, so $F_j(\mathbb{Z}/n\mathbb{Z}) = 0$. If $T \subsetneq \mathbb{Z}/n\mathbb{Z}$, then the digraph $(\mathbb{Z}/n\mathbb{Z}, \{(i, i+1) : i \in T\})$ is acyclic and decomposes into exactly $n - |T|$ vertex-disjoint directed paths (including isolated vertices as paths of length $1$ vertex) with vertex counts $c_1(T), \dots, c_{n-|T|}(T)$ satisfying $\sum_{t=1}^{n-|T|} c_t(T) = n$. Maps on distinct components are independent, and a strictly increasing map from a path of $c$ vertices into $\{0, \dots, j-1\}$ is uniquely determined by its $c$-element image subset, so there are $\binom{j}{c}$ choices. Hence
$$F_j(T) = \prod_{t=1}^{n-|T|} \binom{j}{c_t(T)} \qquad (T \subsetneq \mathbb{Z}/n\mathbb{Z}).$$
For each map $f : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, j-1\}$, set $A(f) = \{i \in \mathbb{Z}/n\mathbb{Z} : f(i) < f(i+1)\}$. Then $f$ is counted by $E_j(S)$ iff $A(f) = S$, and by $F_j(T)$ iff $T \subseteq A(f)$. Therefore
$$\sum_{S \subseteq T \subseteq \mathbb{Z}/n\mathbb{Z}} (-1)^{|T|-|S|} F_j(T) = \sum_{f} \sum_{S \subseteq T \subseteq A(f)} (-1)^{|T|-|S|} = \sum_{f : A(f)=S} 1 = E_j(S),$$
since the inner sum is $(1-1)^{|A(f)\setminus S|} = \mathbf{1}_{A(f)=S}$ when $S \subseteq A(f)$ and $0$ otherwise. Dropping the zero term $T = \mathbb{Z}/n\mathbb{Z}$ and substituting into Lemma 1(1)–(2) gives the stated formulas for $S_r(S)$ and $|[S]|$. Finally, the equivalence classes $[S]$ partition all block-sequential update schedules (ordered set partitions of $\mathbb{Z}/n\mathbb{Z}$), whose total count is $F_n = \sum_{r=1}^n r!\,{n \brace r}$. $\square$

---

### Theorem 2 (Exact Transfer-Matrix Trace Formula and Polynomial-Time Algorithm)
For every $n \ge 1$ and $j \in \{1, \dots, n\}$, define $j \times j$ integer matrices $M_0^{(j)}, M_1^{(j)}$ indexed by $\{0, \dots, j-1\}$ by
$$\bigl(M_0^{(j)}\bigr)_{a,b} = \mathbf{1}_{a \ge b}, \qquad \bigl(M_1^{(j)}\bigr)_{a,b} = \mathbf{1}_{a < b}.$$
For every $S \subsetneq \mathbb{Z}/n\mathbb{Z}$ with characteristic word $w = (w_0, \dots, w_{n-1}) \in \{0, 1\}^n \setminus \{1^n\}$,
$$E_j(S) = \operatorname{tr}\!\left(M_{w_0}^{(j)} M_{w_1}^{(j)} \cdots M_{w_{n-1}}^{(j)}\right), \qquad |[S]| = \sum_{j=1}^n w_{n,j} \operatorname{tr}\!\left(M_{w_0}^{(j)} M_{w_1}^{(j)} \cdots M_{w_{n-1}}^{(j)}\right).$$
Consequently, given $S$ (or $w$), the exact value of $|[S]|$ (and all $S_r(S)$ for $1 \le r \le n$) can be computed in $O(n^4)$ exact integer additions and multiplications, and in $O(n^5 \log n)$ bit operations (strongly polynomial in $n$).

**Proof.**
Expanding the matrix product and trace yields
$$\operatorname{tr}\!\left(M_{w_0}^{(j)} M_{w_1}^{(j)} \cdots M_{w_{n-1}}^{(j)}\right) = \sum_{a_0, \dots, a_{n-1} \in \{0, \dots, j-1\}} \prod_{i=0}^{n-1} \bigl(M_{w_i}^{(j)}\bigr)_{a_i, a_{i+1 \bmod n}}.$$
A tuple $(a_0, \dots, a_{n-1}) \in \{0, \dots, j-1\}^n$ contributes $1$ if and only if $a_i < a_{i+1 \bmod n}$ whenever $w_i = 1$ (i.e., $i \in S$) and $a_i \ge a_{i+1 \bmod n}$ whenever $w_i = 0$ (i.e., $i \notin S$), and contributes $0$ otherwise. Thus the trace equals $E_j(S)$, and Lemma 1(2) gives the formula for $|[S]|$.

For the complexity bound, start with $A = I_j$ and multiply successively on the right by $M_{w_0}^{(j)}, \dots, M_{w_{n-1}}^{(j)}$. For any $j \times j$ matrix $A$:
$$\bigl(A M_1^{(j)}\bigr)_{a,b} = \sum_{c=0}^{b-1} A_{a,c}, \qquad \bigl(A M_0^{(j)}\bigr)_{a,b} = \sum_{c=b}^{j-1} A_{a,c},$$
so each row is updated by a single prefix sum (when $w_i = 1$) or suffix sum (when $w_i = 0$) in $O(j)$ additions, giving $O(j^2)$ additions per step and $O(nj^2)$ additions for a fixed $j$. Summing over $j = 1, \dots, n$ takes $\sum_{j=1}^n O(nj^2) = O(n^4)$ additions (plus $O(n^2)$ additions to build Pascal's triangle and $w_{n,j}$, and $n$ multiplications for $\sum_j w_{n,j} E_j(S)$; computing all $S_r(S)$ similarly uses $O(n^2)$ multiplications). Since every entry of $A$ after $t \le n$ steps counts a subset of tuples in $\{0, \dots, j-1\}^t$, every intermediate integer lies in $[0, j^n] \subseteq [0, n^n]$ and uses $O(n \log n)$ bits, and $|w_{n,j}| \le \sum_{r=j}^n \binom{r}{j} = \binom{n+1}{j+1} \le 2^{n+1}$ uses $O(n)$ bits. Hence the total bit complexity is $O(n^5 \log n)$. $\square$

---

### Theorem 3 (Exact Closed Form and Recurrence for Consecutive Inversions — OEIS A112857)
Let $n \ge 2$ and $0 \le k \le n - 1$, and let $S_{n,k}^{\mathrm{cons}}$ denote any set of $k$ consecutive arcs in $\mathbb{Z}/n\mathbb{Z}$ (characteristic word $0^{n-k} 1^k$ up to cyclic shift).
1. For $k = 0$: $S_1(S_{n,0}^{\mathrm{cons}}) = 1$, $S_r(S_{n,0}^{\mathrm{cons}}) = 0$ for $r \ge 2$, and $|[S_{n,0}^{\mathrm{cons}}]| = 1$.
2. For $1 \le k \le n - 1$:
   $$S_r\bigl(S_{n,k}^{\mathrm{cons}}\bigr) = \begin{cases} \binom{r-2}{k-1}\binom{n-1}{r-1} & \text{if } k+1 \le r \le n, \\ 0 & \text{if } 1 \le r \le k, \end{cases}$$
   and
   $$\bigl|[S_{n,k}^{\mathrm{cons}}]\bigr| = \sum_{r=k+1}^n \binom{r-2}{k-1}\binom{n-1}{r-1} = \sum_{i=0}^{n-k-1} \binom{k+i-1}{i} 2^i = T(n-1, k),$$
   where $T(m, k)$ is the triangle OEIS A112857 uniquely defined by $T(m, 0) = 1$ ($m \ge 0$), $T(k, k) = 1$ ($k \ge 1$), and $T(m, k) = 2T(m-1, k) + T(m-1, k-1)$ ($m > k \ge 1$).
3. Special cases: $|[S_{n,n-1}^{\mathrm{cons}}]| = 1$, $|[S_{n,1}^{\mathrm{cons}}]| = 2^{n-1} - 1$, and $|[S_{n,n-2}^{\mathrm{cons}}]| = 2n - 3$ (for $n \ge 3$).

**Proof.**
1. For $w = 0^n$, the constraints $s_0 \ge s_1 \ge \dots \ge s_{n-1} \ge s_0$ force $s_0 = \dots = s_{n-1} = 0$, so $S_r = \mathbf{1}_{r=1}$ and $|[S_{n,0}^{\mathrm{cons}}]| = 1$.
2. By cyclic shift invariance (Lemma 1(3)), take $w = 0^{n-k} 1^k$. A schedule $s : \mathbb{Z}/n\mathbb{Z} \twoheadrightarrow \{0, \dots, r-1\}$ belongs to $[S_{n,k}^{\mathrm{cons}}]$ iff
   $$s_0 \ge s_1 \ge \dots \ge s_{n-k} < s_{n-k+1} < \dots < s_{n-1} < s_0.$$
   The strict chain $s_{n-k} < s_{n-k+1} < \dots < s_{n-1} < s_0$ has $k + 1$ distinct elements, so $S_r = 0$ for $r \le k$. Suppose $k + 1 \le r \le n$. Every $s_i$ lies in $[s_{n-k}, s_0]$ (for $0 \le i \le n-k$ by the weak chain, and for $n-k+1 \le i \le n-1$ by the strict chain). By surjectivity onto $\{0, \dots, r-1\}$, we must have $s_{n-k} = 0$ and $s_0 = r - 1$.

   The $k - 1$ intermediate values $A = \{s_{n-k+1}, \dots, s_{n-1}\}$ form an arbitrary $(k-1)$-subset of $\{1, \dots, r-2\}$, giving $\binom{r-2}{k-1}$ choices (when $k = 1$, $A = \emptyset$ and $\binom{r-2}{0} = 1$). Fix $A$, and let $B = \{1, \dots, r-2\} \setminus A$, so $|B| = r - k - 1$. Since $s_1 \ge s_2 \ge \dots \ge s_{n-k-1}$ is weakly decreasing with entries in $\{0, \dots, r-1\}$, it is uniquely determined by the multiplicity tuple $(m_0, \dots, m_{r-1}) \in \mathbb{Z}_{\ge 0}^r$ where $m_v = |\{i \in \{1, \dots, n-k-1\} : s_i = v\}|$. These multiplicities must satisfy $\sum_{v=0}^{r-1} m_v = n - k - 1$, and surjectivity onto $\{0, \dots, r-1\}$ holds iff $m_v \ge 1$ for every $v \in B$ (since $\{0, r-1\} \cup A$ already appear as $s_{n-k}, s_0, s_{n-k+1}, \dots, s_{n-1}$). Setting $m'_v = m_v - 1$ for $v \in B$ and $m'_v = m_v$ for $v \notin B$ gives a bijection with tuples $(m'_0, \dots, m'_{r-1}) \in \mathbb{Z}_{\ge 0}^r$ summing to $(n-k-1) - (r-k-1) = n - r$. By stars and bars, the number of such tuples is $\binom{(n-r)+r-1}{r-1} = \binom{n-1}{r-1}$. Multiplying by $\binom{r-2}{k-1}$ proves the formula for $S_r(S_{n,k}^{\mathrm{cons}})$.

   Next, define for $m \ge k \ge 1$:
   $$U(m, k) = \sum_{r=k+1}^{m+1} \binom{r-2}{k-1}\binom{m}{r-1}, \qquad V(m, k) = \sum_{i=0}^{m-k} \binom{k+i-1}{i} 2^i,$$
   and set $U(m, 0) = V(m, 0) = 1$ for $m \ge 0$. Clearly $U(k, k) = \binom{k-1}{k-1}\binom{k}{k} = 1$ and $V(k, k) = \binom{k-1}{0}2^0 = 1$. For $k = 1$ and $m \ge 1$:
   $$U(m, 1) = \sum_{r=2}^{m+1} \binom{m}{r-1} = 2^m - 1 = \sum_{i=0}^{m-1} 2^i = V(m, 1),$$
   which satisfies $2(2^{m-1}-1) + 1 = 2^m - 1$. For $m > k \ge 2$, apply Pascal's identity $\binom{m}{r-1} = \binom{m-1}{r-1} + \binom{m-1}{r-2}$ to $U(m, k)$:
   $$U(m, k) = \sum_{r=k+1}^m \binom{r-2}{k-1}\binom{m-1}{r-1} + \sum_{s=k}^m \binom{s-1}{k-1}\binom{m-1}{s-1}$$
   (setting $s = r - 1$ in the second sum). Using $\binom{s-1}{k-1} = \binom{s-2}{k-1} + \binom{s-2}{k-2}$ for all $s \in \{k, \dots, m\}$ (with the standard convention $\binom{k-2}{k-1} = 0$ at $s = k$), the second sum splits into $U(m-1, k) + U(m-1, k-1)$, yielding $U(m, k) = 2U(m-1, k) + U(m-1, k-1)$. For $V(m, k)$ with $m > k \ge 2$,
   $$2V(m-1, k) + V(m-1, k-1) = \sum_{i=0}^{m-k-1} \binom{k+i-1}{i} 2^{i+1} + \sum_{j=0}^{m-k} \binom{k+j-2}{j} 2^j.$$
   Setting $j = i + 1$ in the first sum and combining via $\binom{k+j-2}{j-1} + \binom{k+j-2}{j} = \binom{k+j-1}{j}$ for $1 \le j \le m - k$ (with the $j = 0$ term equal to $\binom{k-2}{0} = 1 = \binom{k-1}{0}$) gives $V(m, k)$. By induction on $m$, $U(m, k) = V(m, k) = T(m, k)$ for all $m \ge k \ge 0$. Setting $m = n - 1$ yields $|[S_{n,k}^{\mathrm{cons}}]| = T(n-1, k)$.
3. Substitute $k = n-1$ ($i=0$ only: $1$), $k = 1$ ($\sum_{i=0}^{n-2} 2^i = 2^{n-1}-1$), and $k = n-2$ ($i=0,1$: $1 + 2(n-2) = 2n-3$). $\square$

---

### Theorem 4 (Sharp Universal Lower Bound and Exponential Growth)
For every $n \ge 2$, every $0 \le k \le n - 1$, and every subset $S \subsetneq \mathbb{Z}/n\mathbb{Z}$ with $|S| = k$:
1. $S_r(S) \ge S_r(S_{n,k}^{\mathrm{cons}})$ for every $1 \le r \le n$.
2. $|[S]| \ge |[S_{n,k}^{\mathrm{cons}}]|$, with equality **if and only if** $S$ consists of $k$ consecutive arcs (or $k = 0$).
3. *(Corollary — exponential lower bound)* For every $1 \le k \le n - 1$,
   $$|[S]| \ge \binom{n-2}{k-1} 2^{n-k-1},$$
   and for $1 \le k \le n - 2$, $|[S]| \ge \max\bigl(2n - 3,\, \binom{n-2}{k-1} 2^{n-k-1}\bigr)$. (For $k = \lfloor \alpha n \rfloor$ with fixed $\alpha \in (0, 1)$, $\binom{n-2}{k-1} 2^{n-k-1}$ grows exponentially in $n$ with base $\alpha^{-\alpha}(1-\alpha)^{-(1-\alpha)} 2^{1-\alpha} > 1$, since binary entropy $h(\alpha) = -\alpha\ln\alpha-(1-\alpha)\ln(1-\alpha) > 0$ and $(1-\alpha)\ln 2 > 0$.)

**Proof.**
If $k = 0$ or $k = n - 1$, every $S$ of size $k$ is a cyclic shift of $S_{n,k}^{\mathrm{cons}}$, so (1)–(2) hold with equality. Assume $1 \le k \le n - 2$.

Let $w \in \{0, 1\}^n$ be the characteristic word of $S$, and let $t \ge 1$ be the number of maximal cyclic runs of $1$s in $w$. If $t = 1$, then $S$ is a cyclic shift of $S_{n,k}^{\mathrm{cons}}$. Suppose $t \ge 2$. We first show that we can strictly decrease $t$ by $1$ (keeping $n$ and $k$ fixed) without increasing $S_r$ for any $1 \le r \le n$.

By cyclic shift invariance (Lemma 1(3)), shift $w$ so that it begins with the last $0$ of a maximal $0$-run immediately preceding a maximal $1$-run:
$$w = 0\, 1^a\, 0^b\, 1^c\, u,$$
where $a, b, c \ge 1$ and $u \in \{0, 1\}^{n-L}$ with $L = a + b + c + 1 \le n$. (If $u$ is nonempty, then $u$ begins with $0$ because $1^c$ is a maximal $1$-run.) Define
$$w' = 0^{b+1}\, 1^{a+c}\, u,$$
and let $S'$ be the corresponding subset of $\mathbb{Z}/n\mathbb{Z}$. Then $|w'| = n$, $|S'| = k$, and the two maximal $1$-runs $1^a$ and $1^c$ merge into a single maximal $1$-run $1^{a+c}$ (bracketed by $0^{b+1}$ on the left and by either $0$ or, when $u$ is empty, wrapping around to $0^{b+1}$ on the right), so $w'$ has exactly $t - 1$ maximal cyclic $1$-runs.

We construct an explicit multiset-preserving injection $\Phi : \mathcal{S}_r(S') \hookrightarrow \mathcal{S}_r(S)$ for every $1 \le r \le n$. Given $s' \in \mathcal{S}_r(S')$, let $x = s'(0)$ and $y = s'(L \bmod n)$ (note that $y = x$ when $L = n$, i.e., $u = \emptyset$). Keep $s'(0)$ and all $s'(i)$ for $L \le i \le n-1$ fixed; this automatically preserves the inequalities on all edges in $u$. Write the $L - 1 = a + b + c$ internal values $(s'(1), \dots, s'(L-1))$ as
$$(v_1, \dots, v_b,\, u_0, u_1, \dots, u_{a+c-1}),$$
which satisfy the $w'$-prefix constraints
$$x \ge v_1 \ge \dots \ge v_b \ge u_0 < u_1 < \dots < u_{a+c-1} < y.$$
Define the new internal tuple $(s(1), \dots, s(L-1)) = (p_0, \dots, p_a,\, q_1, \dots, q_{b-1},\, r_0, r_1, \dots, r_{c-1})$ (where the block $(q_1, \dots, q_{b-1})$ is empty if $b = 1$, and $(r_1, \dots, r_{c-1})$ is empty if $c = 1$), which must satisfy the $w$-prefix constraints
$$x \ge p_0 < p_1 < \dots < p_a \ge q_1 \ge \dots \ge q_{b-1} \ge r_0 < r_1 < \dots < r_{c-1} < y,$$
by two cases:
- **Case 1 ($v_1 \le u_a$):** Set
  $$(p_0, \dots, p_a) = (u_0, \dots, u_a), \qquad (q_1, \dots, q_{b-1}, r_0) = (v_1, \dots, v_b), \qquad (r_1, \dots, r_{c-1}) = (u_{a+1}, \dots, u_{a+c-1}).$$
  Check every inequality: $x \ge v_1 \ge u_0 = p_0$; $p_0 < \dots < p_a$ since $u_0 < \dots < u_a$; $p_a = u_a \ge v_1 \ge \dots \ge v_b = r_0$ (covering both $b=1$ and $b \ge 2$); and $r_0 = v_b \le v_1 \le u_a < u_{a+1} < \dots < u_{a+c-1} < y$ (and $r_0 \le u_a < y$ when $c = 1$). Moreover, $p_0 = u_0 \le v_b = r_0$.
- **Case 2 ($v_1 > u_a$):** Set
  $$(p_0, \dots, p_{a-1}, p_a) = (u_1, \dots, u_a, v_1), \qquad (q_1, \dots, q_{b-1}, r_0) = (v_2, \dots, v_b, u_0), \qquad (r_1, \dots, r_{c-1}) = (u_{a+1}, \dots, u_{a+c-1}).$$
  Check every inequality (noting $a \ge 1$, so $u_1$ exists and $u_0 < u_1 \le u_a$): $x \ge v_1 > u_a \ge u_1 = p_0$; $p_0 < \dots < p_{a-1} = u_a < v_1 = p_a$; $p_a = v_1 \ge v_2 \ge \dots \ge v_b \ge u_0 = r_0$ (when $b = 1$, this is $v_1 > u_a > u_0$); and $r_0 = u_0 < u_{a+1} < \dots < u_{a+c-1} < y$ (and $r_0 = u_0 < u_a < y$ when $c = 1$). Moreover, $p_0 = u_1 > u_0 = r_0$.

Note that the argument works identically when $L = n$ and $x = y$. In both cases, $(s(1), \dots, s(L-1))$ is a permutation of $(s'(1), \dots, s'(L-1))$, so $\operatorname{im}(s) = \operatorname{im}(s') = \{0, \dots, r-1\}$ and hence $s \in \mathcal{S}_r(S)$. The map $\Phi$ is injective: within Case 1 it is a fixed invertible permutation of the internal coordinates; within Case 2 it is a fixed invertible permutation of the internal coordinates; and the images of Cases 1 and 2 are disjoint because Case 1 satisfies $p_0 \le r_0$ while Case 2 satisfies $p_0 > r_0$. Thus $S_r(S') \le S_r(S)$ for all $1 \le r \le n$.

By induction on $t \ge 1$, we obtain $S_r(S_{n,k}^{\mathrm{cons}}) \le S_r(S)$ for all $1 \le r \le n$, proving (1) and the inequality in (2).

For strictness when $t \ge 2$: write the maximal cyclic $1$-runs of $w$ as $R_1, \dots, R_t$ with lengths $p_1, \dots, p_t \ge 1$ ($\sum_{j=1}^t p_j = k$), and let $\ell = \max_{1 \le j \le t} p_j$. Since $t \ge 2$, $\ell \le k - 1$, so $r^* := \ell + 1 \le k$. By Theorem 3(2), $S_{r^*}(S_{n,k}^{\mathrm{cons}}) = 0$. On the other hand, because $t \ge 2$ and every maximal $0$-run has length at least $1$, the vertex sets $V(R_1), \dots, V(R_t)$ (each $R_j$ having $p_j + 1$ consecutive vertices) are pairwise vertex-disjoint. Define $s : \mathbb{Z}/n\mathbb{Z} \to \{0, \dots, \ell\}$ by assigning the values $0, 1, \dots, p_j$ consecutively along each run $R_j$, and assigning $0$ to every remaining vertex (the internal vertices of $0$-runs). Then:
- Every $1$-edge lies inside some $R_j$ and transitions from $m$ to $m + 1$ ($m < m + 1$).
- Every $0$-edge starts at either the final vertex of some $R_j$ (value $p_j$) or an internal vertex of a $0$-run (value $0$), and ends at either an internal vertex of a $0$-run (value $0$) or the initial vertex of $R_{j+1}$ (value $0$); in all cases the inequality is $p_j \ge 0$ or $0 \ge 0$.
- The image of $s$ is $\bigcup_{j=1}^t \{0, \dots, p_j\} = \{0, \dots, \ell\} = \{0, \dots, r^* - 1\}$.

Hence $s \in \mathcal{S}_{r^*}(S)$, so $S_{r^*}(S) \ge 1 > 0 = S_{r^*}(S_{n,k}^{\mathrm{cons}})$, and summing over $r$ yields $|[S]| > |[S_{n,k}^{\mathrm{cons}}]|$. This completes (2).

Finally, (3) follows from (2) and Theorem 3(2) by retaining only the final term $i = n - k - 1$ of $T(n-1, k) = \sum_{i=0}^{n-k-1} \binom{k+i-1}{i} 2^i$, giving $\binom{n-2}{n-k-1} 2^{n-k-1} = \binom{n-2}{k-1} 2^{n-k-1}$. To verify $T(m, k) \ge 2m - 1$ for all $m \ge 2$ and $1 \le k \le m - 1$, induct on $m$: at $m = 2$, $k = 1$ gives $T(2, 1) = 3 = 2(2) - 1$; for $m \ge 3$ and $k = m - 1$, Theorem 3(3) gives $T(m, m-1) = 2m - 1$; and for $m \ge 3$ and $1 \le k \le m - 2$, the recurrence yields $T(m, k) = 2T(m-1, k) + T(m-1, k-1) \ge 2(2m - 3) + 1 = 4m - 5 > 2m - 1$ (since $2m - 4 \ge 2$). Setting $m = n - 1$ gives $|[S]| \ge |[S_{n,k}^{\mathrm{cons}}]| = T(n-1, k) \ge 2n - 3$ for all $1 \le k \le n - 2$. $\square$

---

## 3. Summary of Exact Values for Small $n$

| $n$ | $F_n = \sum |[S]|$ | Representative necklaces $w$ and exact $|[S]|$ |
|-----|--------------------|------------------------------------------------|
| $2$ | $3$ | `00`: $1$; `01`: $1$ |
| $3$ | $13$ | `000`: $1$; `001`: $3$; `011`: $1$ |
| $4$ | $75$ | `0000`: $1$; `0001`: $7$; `0011`: $5$; `0101`: $11$; `0111`: $1$ |
| $5$ | $541$ | `00000`: $1$; `00001`: $15$; `00011`: $17$; `00101`: $45$; `00111`: $7$; `01011`: $23$; `01111`: $1$ |
| $6$ | $4683$ | `000000`: $1$; `000001`: $31$; `000011`: $49$; `000101`: $145$; `001001`: $189$; `000111`: $31$; `001011`/`010011`: $127$; `010101`: $289$; `001111`: $9$; `010111`: $39$; `011011`: $61$; `011111`: $1$ |

All values, identities, and the multiset-preserving injection $\Phi$ are independently verified in exact pure-integer arithmetic by `verify.py` (which prints `ALL_CHECKS_PASSED` and exits `0`).

