# Proof: Unconditional Refutation of the 'Determinant of Immanants' Conjecture (`arXiv:1111.0582v1`, `conj:minor-conjecture`)

**Verdict:** **NO — FALSE.** For **every** commutative ring/field $\mathbb{F}$ (including $\mathrm{char}(\mathbb{F}) = 0$) and **every** matrix dimension $n \ge k + m$, `Conjecture \ref{conj:minor-conjecture}` (`jacobian.tex` L1198–1209, L1895–1907) fails **already at $c = 0$** (the completely unprojected symbolic matrix $M' = M = (x_{ij})$):
1. (**Global algebraic dependence:**) The family $\mathcal{M}(\mathbf{S}_t)$ of $m = |S_1|\cdots|S_t|$ principal minors has transcendence degree at most $k^2 + 1$ over $\mathbb{F}$ in *all* $n^2$ variables $x_{ij}$ (Theorem 1). Hence whenever $m > k^2 + 1$ (e.g., $t = 5$, $|S_1|=\dots=|S_5|=3$, $k=15$, $m=243 > 226$), $\mathcal{M}(\mathbf{S}_t)$ is algebraically dependent and every $m \times m$ minor of its Jacobian vanishes identically.
2. (**Direct rank bound on $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))$ over every field:**) For every $t \ge 1$, every partition $\mathbf{S}_t = \{S_1,\dots,S_t\}$ of $\mathbf{x}_k$, and every disjoint set $\mathbf{y}_m$ of $m$ diagonal variables,
   $$\operatorname{rank}_{\mathbb{F}(x_{ij})} J_{\mathbf{y}_m}\big(\mathcal{M}(\mathbf{S}_t)\big) \;\le\; W(\mathbf{S}_t) \;:=\; 1 + k^2 - \sum_{r=1}^t |S_r|\bigl(|S_r|-1\bigr)$$
   (Theorem 2). Whenever $m > W(\mathbf{S}_t)$ — in particular at **$t = 4$, $(|S_1|,|S_2|,|S_3|,|S_4|) = (3,4,4,4)$ ($k = 15, m = 192 > W = 184$)**, at **$t = 5$, $(3,3,3,3,3)$ ($k = 15, m = 243 > W = 196$)**, and at the doubly-exponential block sizes $|S_i| = \prod_{j < i}|S_j|$ ($|S_1|=2$, $t = 5$: **$(2,2,4,16,256)$ gives $k = 280, m = 65536 \gg W = 12865$**) — the formal polynomial $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \in \mathbb{Z}[x_{ij}]$ is **identically zero** for all $n \ge k + m$.

*(Note on scope: `jacobian.tex` L1198–1209 and L1895–1907 state the conjecture verbatim for the $t^{\text{th}}$-order principal minors of $M'$, i.e. determinant minors; the permanent analogue does not admit the $M^{-1}$ complementary-minor factorization below. Also, computationally at characteristic $p = 10^9+7$, rank deficiency already occurs at $t = 3$, $|S_1|=|S_2|=|S_3|=6$ ($k = 18, m = 216$, generic rank $215 < 216$), at $t = 5$, $(2,3,3,3,3)$ ($k = 14, m = 162$, generic rank $151 < 162$), and at $t = 8$, $(2,\dots,2)$ ($k = 16, m = 256 > W = 241$, generic rank $202 < 256$); Theorems 1 and 2 give completely elementary, zero-computation proofs for $(3,4,4,4)$, $(3,3,3,3,3)$, and $(2,2,4,16,256)$.)*

---

## 1. Self-Contained Proof of Jacobi's Complementary Minor Identity

Let $\mathbb{F}$ be any field, $K = \mathbb{F}(x_{ij} : 1 \le i,j \le n)$ the rational function field over $\mathbb{F}$, and $M = (x_{ij}) \in K^{n \times n}$. Since $\det(M) \neq 0$ in $K$, $M$ is invertible over $K$; set $R := M^{-1} \in K^{n \times n}$. For any subset $I \subseteq [n]$ of size $s$, write $M_I := \det(M_{I^c, I^c})$ (where $I^c := [n] \setminus I$) for the principal minor of $M$ with pivot set $I$, and $R_{I, I}$ for the $s \times s$ principal submatrix of $R$ on rows and columns $I$.

**Lemma 1 (Jacobi Complementary Minor Identity).** *For every $I \subseteq [n]$,*
$$M_I \;=\; \det(M) \cdot \det(R_{I, I}) \quad \text{in } K.$$

*Proof.* Simultaneously permuting rows and columns by the same permutation $\pi \in S_n$ preserves $\det(M)$, $M_I$, and $\det(R_{I,I})$ (since $\pi R \pi^{-1} = (\pi M \pi^{-1})^{-1}$ and $\det(\pi A \pi^{-1}) = \det(A)$). Thus assume without loss of generality that $I = \{1, \dots, s\}$ and $I^c = \{s+1, \dots, n\}$. Partition $M$ and $R$ into block matrices:
$$M = \begin{pmatrix} M_{I, I} & M_{I, I^c} \\ M_{I^c, I} & M_{I^c, I^c} \end{pmatrix}, \qquad R = \begin{pmatrix} R_{I, I} & R_{I, I^c} \\ R_{I^c, I} & R_{I^c, I^c} \end{pmatrix}.$$
Multiplying $M$ on the right by the block matrix $T := \begin{pmatrix} R_{I,I} & 0 \\ R_{I^c, I} & I_{n-s} \end{pmatrix}$ and using $M R = I_n$ on the first $s$ columns gives
$$M T \;=\; \begin{pmatrix} I_s & M_{I, I^c} \\ 0 & M_{I^c, I^c} \end{pmatrix}.$$
Taking determinants of both sides yields $\det(M) \cdot \det(R_{I, I}) = \det(M) \cdot \det(T) = \det(M T) = \det(M_{I^c, I^c}) = M_I$. $\square$

---

## 2. Global Transcendence Degree Obstruction (`Theorem 1`)

**Theorem 1.** *Let $\mathbf{x}_k = \{x_{11}, \dots, x_{kk}\}$ be partitioned into non-empty sets $S_1, \dots, S_t$, and let $m = |S_1| \cdots |S_t|$. For every $n \ge k$, the $m$ principal minors $\mathcal{M}(\mathbf{S}_t) = \{M_B : B \in S_1 \times \dots \times S_t\}$ satisfy $\mathrm{trdeg}_{\mathbb{F}}(\mathcal{M}(\mathbf{S}_t)) \le k^2 + 1$. Consequently, whenever $m > k^2 + 1$ (e.g., $t = 5$, $|S_1|=\dots=|S_5|=3$, $k = 15$, $m = 243 > 226$) and $\mathrm{char}(\mathbb{F}) = 0$, the polynomials $\mathcal{M}(\mathbf{S}_t)$ are algebraically dependent over $\mathbb{F}$, so every $m \times m$ minor of $\mathcal{J}_{\mathbf{x}}(\mathcal{M}(\mathbf{S}_t))$ — in particular $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))$ for every disjoint set $\mathbf{y}_m$ of diagonal variables — is identically zero.*

*Proof.* By Lemma 1, every $M_B \in \mathcal{M}(\mathbf{S}_t)$ equals $\det(M) \cdot \det(R_{B, B})$. Because $B \subseteq \{1,\dots,k\}$ for every $B \in S_1 \times \dots \times S_t$, every entry of $R_{B, B}$ belongs to $\{R_{i,j} : 1 \le i,j \le k\}$. Thus $\mathcal{M}(\mathbf{S}_t) \subseteq \mathbb{F}\bigl(\det(M), \, R_{1,1}, R_{1,2}, \dots, R_{k,k}\bigr)$, a field extension of $\mathbb{F}$ generated by at most $k^2 + 1$ elements, so $\mathrm{trdeg}_{\mathbb{F}}(\mathcal{M}(\mathbf{S}_t)) \le k^2 + 1$. When $m > k^2 + 1$, Fact `\ref{fact:jacobi-criterion}` (`jacobian.tex` L591–597) in characteristic $0$ implies $\mathrm{rank}_{K}\mathcal{J}_{\mathbf{x}}(\mathcal{M}(\mathbf{S}_t)) = \mathrm{trdeg}_{\mathbb{F}}(\mathcal{M}(\mathbf{S}_t)) < m$, so every $m \times m$ minor of $\mathcal{J}_{\mathbf{x}}(\mathcal{M}(\mathbf{S}_t))$ vanishes identically. $\square$

---

## 3. Exact Rank Factorization of $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))$ Over Every Field (`Theorem 2`)

To establish the refutation **uniformly over every field $\mathbb{F}$ and $\mathbb{Z}[x_{ij}]$** (regardless of characteristic) and down to the sharper threshold $W(\mathbf{S}_t) < m$, we factor $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))$ directly.

**Theorem 2.** *Let $n \ge k + m$, let $S_1, \dots, S_t$ be any partition of $\{1, \dots, k\}$ into non-empty sets, and let $Y \subseteq \{k+1, \dots, n\}$ have size $m = |S_1| \cdots |S_t|$ (corresponding to diagonal variables $\mathbf{y}_m = \{x_{yy} : y \in Y\}$ disjoint from $\mathbf{x}_k$). Over $\mathbb{F}(x_{ij})$ for every field $\mathbb{F}$,*
$$\operatorname{rank}_{\mathbb{F}(x_{ij})} J_{\mathbf{y}_m}\big(\mathcal{M}(\mathbf{S}_t)\big) \;\le\; W(\mathbf{S}_t) \;:=\; 1 + k^2 - \sum_{r=1}^t |S_r|\bigl(|S_r| - 1\bigr).$$
*In particular, whenever $m > W(\mathbf{S}_t)$, the polynomial $\det\bigl(J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))\bigr) \in \mathbb{Z}[x_{ij}]$ is identically zero.*

*Proof.* Without loss of generality label $\mathbf{x}_k$ by $\{1,\dots,k\}$ and $\mathbf{y}_m$ by $Y \subseteq \{k+1,\dots,n\}$. For any $B \in S_1 \times \dots \times S_t$ and $y \in Y$, we have $y \notin B$, so $x_{yy}$ appears on the diagonal of $M_{B^c, B^c}$ exactly once. Expanding $\det(M_{B^c, B^c})$ along row $y$ gives
$$\frac{\partial M_B}{\partial x_{yy}} \;=\; M_{B \cup \{y\}}.$$
By Lemma 1 applied to $I = B \cup \{y\}$ (which has size $t + 1$),
$$M_{B \cup \{y\}} \;=\; \det(M) \cdot \det\bigl(R_{B \cup \{y\}, \, B \cup \{y\}}\bigr).$$
Order the indices of $B \cup \{y\}$ with $B$ first and $y$ last, so
$$R_{B \cup \{y\}, \, B \cup \{y\}} \;=\; \begin{pmatrix} R_{B, B} & u_{B, y} \\ v_{B, y}^T & R_{y, y} \end{pmatrix},$$
where $u_{B, y} = (R_{q, y})_{q \in B}$ and $v_{B, y} = (R_{y, p})_{p \in B}$. Performing Laplace cofactor expansion along the last row $(v_{B, y}^T, R_{y,y})$ and then along the last column $(u_{B, y}, R_{y,y})$ of the resulting $t \times t$ cofactors yields
$$\det\bigl(R_{B \cup \{y\}, \, B \cup \{y\}}\bigr) \;=\; R_{y, y} \det(R_{B, B}) \;-\; \sum_{p \in B} \sum_{q \in B} \bigl(\operatorname{adj}(R_{B, B})\bigr)_{p, q} \, R_{y, p} R_{q, y},$$
since for $p, q \in [t]$ in row $t+1$ and column $t+1$, the sign is $(-1)^{(t+1)+p + t+q} = -(-1)^{p+q}$ and $\bigl(\operatorname{adj}(R_{B, B})\bigr)_{p, q} = (-1)^{p+q}\det((R_{B, B})_{\text{del } q, \text{del } p})$.

Define the index set of ordered pairs that can co-occur in a single $B \in S_1 \times \dots \times S_t$:
$$\mathcal{P} \;:=\; \bigl\{ (p, q) \in [k] \times [k] : p = q \text{ or } p, q \text{ lie in distinct blocks } S_a \neq S_b \bigr\}.$$
Its cardinality is
$$|\mathcal{P}| \;=\; k^2 - \sum_{r=1}^t |S_r|\bigl(|S_r| - 1\bigr), \qquad W(\mathbf{S}_t) := 1 + |\mathcal{P}|.$$
Define $U \in K^{m \times W}$ (rows indexed by $B \in S_1 \times \dots \times S_t$, columns by $\{0\} \sqcup \mathcal{P}$) and $V \in K^{W \times m}$ (columns indexed by $y \in Y$) by
$$U_{B, 0} := \det(R_{B, B}), \qquad U_{B, (p, q)} := \begin{cases} -\bigl(\operatorname{adj}(R_{B, B})\bigr)_{p, q} & \text{if } p, q \in B,\\ 0 & \text{otherwise,} \end{cases}$$
$$V_{0, y} := R_{y, y}, \qquad V_{(p, q), y} := R_{y, p} R_{q, y}.$$
Note carefully that $U$ depends *only* on $B$ (and $R_{\mathbf{x}_k, \mathbf{x}_k}$), while $V$ depends *only* on $y$: no off-diagonal entry $R_{y, y'}$ ($y \neq y'$) enters the product. Summing over $\{0\} \sqcup \mathcal{P}$ gives entrywise equality in $K^{m \times m}$:
$$J_{\mathbf{y}_m}\big(\mathcal{M}(\mathbf{S}_t)\big) \;=\; \det(M) \cdot U \cdot V.$$
Therefore $\operatorname{rank}_K J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \le W(\mathbf{S}_t)$. If $m > W(\mathbf{S}_t)$, then $\det(J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))) = 0$ in $K = \mathbb{F}(x_{ij})$. Because $\det(J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))) \in \mathbb{Z}[x_{ij}]$ and $\mathbb{Z}[x_{ij}] \hookrightarrow \mathbb{Q}(x_{ij})$ is injective, the formal polynomial $\det(J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)))$ is identically zero in $\mathbb{Z}[x_{ij}]$, and hence vanishes under reduction modulo every prime and specialization over every field $\mathbb{F}$. $\square$

---

## 4. Concrete Counterexample Families and Impact on `Theorem \ref{thm:cond_lbnd_dDok}`

Applying Theorem 2 at $c = 0$ (unprojected $M' = M$) immediately refutes `Conjecture \ref{conj:minor-conjecture}` (`jacobian.tex` L1198–1209, L1895–1907) for all $n \ge k + m$:
- **Smallest explicit `W < m` witness:** $t = 4$, $(|S_1|,|S_2|,|S_3|,|S_4|) = (3,4,4,4)$ gives $k = 15$, $m = 192$, $W(\mathbf{S}_4) = 1 + 225 - (6 + 12 + 12 + 12) = 184 < 192$ (computational rank at generic mod-$p$ matrices is $166 < 192$, verified at $n = 210$ against direct matrix minors in [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/agrawal-1111.0582-det-immanants-jacobian/verify.py)).
- **Equal-block witness hitting both Theorem 1 and Theorem 2:** $t = 5$, $|S_1|=\dots=|S_5|=3$ gives $k = 15$, $m = 243 > k^2 + 1 = 226 > W(\mathbf{S}_5) = 196$.
- **Paper's doubly-exponential block schedule (`jacobian.tex` L1215–1217, L2042–2043):** With $|S_1| = b = 2$ and $|S_i| = \prod_{j=1}^{i-1}|S_j|$ for $2 \le i \le t$, at $t = 5$ we have $(|S_1|,\dots,|S_5|) = (2,2,4,16,256)$, $k = 280$, $m = 65536$, and $W(\mathbf{S}_5) = 1 + 280^2 - (2 + 2 + 12 + 240 + 65280) = 12865 \ll 65536$.
- **Consequence for `Theorem \ref{thm:cond_lbnd_dDok}` (`jacobian.tex` L1971–2150):** Once the depth-descent iteration reaches $t = D - 2 \ge 5$ (or $t = 4$ with block sizes $(3,4,4,4)$) under the block schedule $m_\ell = |S_1|\cdots|S_{\ell-1}|$, the resulting Jacobian minors $N_i$ of $\mathcal{J}_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t))$ vanish identically on the unprojected matrix $M$ itself, blocking the non-vanishing requirement at `jacobian.tex` L2087–2101.
