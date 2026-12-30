# Proof: Complete Classification of Quasi-Polish Spaces by the Wadge Degree of Admissible TR Kernels

We completely resolve the open question in Section 8 of Victor Selivanov, *"Total Representations"* (`arXiv:1304.1239v1`, *LMCS* `9(2:05)2013`, `1304.1239v1.tex` L1634–1650).

Throughout, $X$ is a **non-empty** quasi-Polish space (a countably based $T_0$ space homeomorphic to a $\mathbf{\Pi}^0_2$-subspace of $P(\omega)$ under the Scott topology, where basic opens are $\{S \subseteq \omega : F \subseteq S\}$ for finite $F \subseteq \omega$), $\mathcal{N} = \omega^\omega$ is the Baire space, $\langle \cdot, \cdot \rangle : \mathcal{N} \times \mathcal{N} \to \mathcal{N}$ is a fixed homeomorphism, $\Delta_X = \{(x, x) : x \in X\} \subseteq X \times X$, and $\Delta_X^c = (X \times X) \setminus \Delta_X$. For any admissible total representation (TR) $\alpha : \mathcal{N} \to X$, its kernel relation is $E_\alpha = \{\langle a, b \rangle : \alpha(a) = \alpha(b)\} \subseteq \mathcal{N}$.

Recall Selivanov's notation (`1304.1239v1.tex` L465–479): every ordinal $\xi$ writes uniquely as $\xi = \lambda + n$ where $\lambda$ is $0$ or an infinite limit ordinal and $n < \omega$; let $r(\xi) = n \bmod 2 \in \{0, 1\}$ ($\xi$ is *even* if $r(\xi) = 0$, *odd* if $r(\xi) = 1$). For any topological space $W$, ordinal $\xi < \omega_1$, and sequence $\{A_\beta\}_{\beta < \xi}$ of open sets in $W$,
$$D_\xi(\{A_\beta\}_{\beta < \xi}) = \bigcup\Big\{A_\beta \setminus \bigcup_{\gamma < \beta} A_\gamma \;\Big|\; \beta < \xi,\; r(\beta) \neq r(\xi)\Big\}.$$
Then $\mathbf{\Sigma}^{-1}_\xi(W) = D_\xi(\mathbf{\Sigma}^0_1(W))$, $\mathbf{\Pi}^{-1}_\xi(W) = \{W \setminus S : S \in \mathbf{\Sigma}^{-1}_\xi(W)\}$, and $\mathbf{\Delta}^{-1}_\xi(W) = \mathbf{\Sigma}^{-1}_\xi(W) \cap \mathbf{\Pi}^{-1}_\xi(W)$ (for $\xi \ge 1$). Note that for any $\xi < \omega_1$, $1 + \xi = \xi + 1$ when $\xi < \omega$ and $1 + \xi = \xi$ when $\xi \ge \omega$; thus the levels $\mathbf{\Delta}^{-1}_{1+\xi}$ range over $\mathbf{\Delta}^{-1}_n$ ($1 \le n < \omega$) and $\mathbf{\Delta}^{-1}_\xi$ ($\omega \le \xi < \omega_1$).

For any topological space $W$ and subset $S \subseteq W$, define the **Hausdorff residue sequence** $\{L_\xi(S)\}_{\xi < \omega_1}$ of closed subsets of $W$ by transfinite recursion:
- $L_0(S) = W$;
- $L_{\xi+1}(S) = \overline{L_\xi(S) \cap S}$ if $\xi$ is even;
- $L_{\xi+1}(S) = \overline{L_\xi(S) \setminus S}$ if $\xi$ is odd;
- $L_\lambda(S) = \bigcap_{\xi < \lambda} L_\xi(S)$ for every limit ordinal $0 < \lambda < \omega_1$.

Define
$$H_\xi(S) = \begin{cases} L_{\xi+1}(S) & \text{if } \xi \text{ is even,} \\ L_{\xi+1}(W \setminus S) & \text{if } \xi \text{ is odd.} \end{cases}$$

Observe two immediate properties for every space $W$, subset $S \subseteq W$, and $\xi \le \eta < \omega_1$:
- **(Monotonicity)** Each $L_\xi(S)$ is closed and $L_\eta(S) \subseteq L_\xi(S)$ (at successor steps, $L_\xi(S) \cap S \subseteq L_\xi(S)$ and $L_\xi(S) \setminus S \subseteq L_\xi(S)$, and $L_\xi(S)$ is closed).
- **(Alternating inclusion)** $L_{\xi+1}(W \setminus S) \subseteq L_\xi(S)$ for all $\xi < \omega_1$ (by transfinite induction: for $\xi = 0$, $L_1(W \setminus S) = \overline{W \setminus S} \subseteq W = L_0(S)$; for $\xi$ even, $L_{\xi+2}(W \setminus S) = \overline{L_{\xi+1}(W \setminus S) \cap S} \subseteq \overline{L_\xi(S) \cap S} = L_{\xi+1}(S)$; for $\xi$ odd, $L_{\xi+2}(W \setminus S) = \overline{L_{\xi+1}(W \setminus S) \setminus S} \subseteq \overline{L_\xi(S) \setminus S} = L_{\xi+1}(S)$; for limit $\lambda$, $L_\lambda(W \setminus S) = \bigcap_{\xi < \lambda} L_{\xi+1}(W \setminus S) \subseteq \bigcap_{\xi < \lambda} L_\xi(S) = L_\lambda(S)$, whence $L_{\lambda+1}(W \setminus S) \subseteq L_\lambda(W \setminus S) \subseteq L_\lambda(S)$). By symmetry, $L_\lambda(S) = L_\lambda(W \setminus S)$ for every limit ordinal $\lambda > 0$.

---

## 1. Exact Characterization of Every Class (Theorem 1)

### Lemma 1 (Hausdorff Residue Characterization in Arbitrary Spaces)
*(Self-contained proof below; related general Hausdorff-residue and countably-based hardness criteria also appear in Callard & Hoyrup, STACS 2020, Thms. 3.6 & 3.8.)*
For every topological space $W$, every $S \subseteq W$, and every ordinal $\xi < \omega_1$:
1. $S \in \mathbf{\Sigma}^{-1}_\xi(W) \iff H_\xi(S) = \emptyset$;
2. $S \in \mathbf{\Pi}^{-1}_\xi(W) \iff H_\xi(W \setminus S) = \emptyset$;
3. For $\xi \ge 1$, $S \in \mathbf{\Delta}^{-1}_\xi(W) \iff H_\xi(S) = H_\xi(W \setminus S) = \emptyset$. Moreover, if $\xi$ is an infinite limit ordinal, $S \in \mathbf{\Delta}^{-1}_\xi(W) \iff L_\xi(S) = \emptyset$.

**Proof.** Part (2) follows from (1) by replacing $S$ with $W \setminus S$, and the first claim of (3) is immediate from (1) and (2).

For (1), suppose first that $S = D_\xi(\{A_\beta\}_{\beta < \xi})$ with each $A_\beta \subseteq W$ open. For $\beta < \xi$, set $U_\beta = \bigcup_{\gamma \le \beta} A_\gamma$ (open, increasing), $C_\beta = W \setminus U_\beta$ (closed, decreasing), and for $\beta \le \xi$, set $C'_\beta = \bigcap_{\gamma < \beta} C_\gamma$ (closed, with $C'_0 = W$, $C'_{\beta+1} = C_\beta$, and $C'_\lambda = \bigcap_{\gamma < \lambda} C_\gamma$ for limit $\lambda$). For each $\beta < \xi$,
$$A_\beta \setminus \bigcup_{\gamma < \beta} A_\gamma = U_\beta \setminus \bigcup_{\gamma < \beta} U_\gamma = C'_\beta \setminus C_\beta.$$
The sets $\{C'_\beta \setminus C_\beta\}_{\beta < \xi}$ are pairwise disjoint and partition $W \setminus C'_\xi$: for any $x \in W \setminus C'_\xi$, the least $\beta < \xi$ with $x \notin C_\beta$ is the unique index with $x \in C'_\beta \setminus C_\beta$.

- *Case 1: $\xi$ is even.* Then $x \in S$ iff $x \in C'_\beta \setminus C_\beta$ for some odd $\beta < \xi$. By transfinite induction on $\beta \le \xi$, $L_\beta(S) \subseteq C'_\beta$:
  - $\beta = 0$: $L_0(S) = W = C'_0$.
  - Limit $\lambda \le \xi$: $L_\lambda(S) = \bigcap_{\gamma < \lambda} L_{\gamma+1}(S) \subseteq \bigcap_{\gamma < \lambda} C'_{\gamma+1} = \bigcap_{\gamma < \lambda} C_\gamma = C'_\lambda$.
  - $\beta \to \beta + 1$ ($\beta < \xi$): assume $L_\beta(S) \subseteq C'_\beta$. If $\beta$ is even, $(C'_\beta \setminus C_\beta) \cap S = \emptyset$, so $L_\beta(S) \cap S \subseteq C'_\beta \cap S \subseteq C_\beta$; since $C_\beta$ is closed, $L_{\beta+1}(S) \subseteq C_\beta = C'_{\beta+1}$. If $\beta$ is odd, $C'_\beta \setminus C_\beta \subseteq S$, so $L_\beta(S) \setminus S \subseteq C'_\beta \setminus S \subseteq C_\beta$; since $C_\beta$ is closed, $L_{\beta+1}(S) \subseteq C_\beta = C'_{\beta+1}$.
  At $\beta = \xi$, $L_\xi(S) \subseteq C'_\xi$ and $C'_\xi \cap S = \emptyset$ (as $S \subseteq W \setminus C'_\xi$), so $H_\xi(S) = L_{\xi+1}(S) = \overline{L_\xi(S) \cap S} = \emptyset$.

- *Case 2: $\xi$ is odd.* Let $T = W \setminus S$. Then $x \in T$ iff either $x \in C'_\xi$, or $x \in C'_\beta \setminus C_\beta$ for some odd $\beta < \xi$. The identical induction gives $L_\beta(T) \subseteq C'_\beta$ for all $\beta \le \xi$. At $\beta = \xi$, $L_\xi(T) \subseteq C'_\xi \subseteq T$, so $H_\xi(S) = L_{\xi+1}(T) = \overline{L_\xi(T) \setminus T} = \emptyset$.

Conversely, suppose $H_\xi(S) = \emptyset$.
- *Case 1: $\xi$ is even*, so $L_{\xi+1}(S) = \emptyset$. Set $A_\beta = W \setminus L_{\beta+1}(S)$ (open) for $\beta < \xi$. Because $\{L_{\gamma+1}(S)\}$ is decreasing, $C_\beta = W \setminus \bigcup_{\gamma \le \beta} A_\gamma = L_{\beta+1}(S)$, and $C'_\beta = \bigcap_{\gamma < \beta} L_{\gamma+1}(S) = L_\beta(S)$ for all $\beta \le \xi$ (at limit $\lambda$, $\bigcap_{\gamma < \lambda} L_{\gamma+1}(S) = \bigcap_{\gamma < \lambda} L_\gamma(S) = L_\lambda(S)$). Take any $x \in W$:
  - If $x \in L_\xi(S) = C'_\xi$: since $\overline{L_\xi(S) \cap S} = L_{\xi+1}(S) = \emptyset$, $x \notin S$; also $x \notin D_\xi(\{A_\beta\})$.
  - Otherwise $x \in L_\beta(S) \setminus L_{\beta+1}(S) = C'_\beta \setminus C_\beta$ for a unique $\beta < \xi$. If $\beta$ is even, $L_\beta(S) \cap S \subseteq L_{\beta+1}(S)$ implies $x \notin S$ (and $x \notin D_\xi(\{A_\beta\})$); if $\beta$ is odd, $L_\beta(S) \setminus S \subseteq L_{\beta+1}(S)$ implies $x \in S$ (and $x \in D_\xi(\{A_\beta\})$).
  Hence $S = D_\xi(\{A_\beta\}_{\beta < \xi}) \in \mathbf{\Sigma}^{-1}_\xi(W)$.

- *Case 2: $\xi$ is odd*, so $L_{\xi+1}(T) = \emptyset$ where $T = W \setminus S$. Set $A_\beta = W \setminus L_{\beta+1}(T)$ (open) for $\beta < \xi$, so $C_\beta = L_{\beta+1}(T)$ and $C'_\beta = L_\beta(T)$. Take any $x \in W$:
  - If $x \in L_\xi(T) = C'_\xi$: since $\overline{L_\xi(T) \setminus T} = L_{\xi+1}(T) = \emptyset$, $x \in T$, so $x \notin S$ (and $x \notin D_\xi(\{A_\beta\})$).
  - Otherwise $x \in L_\beta(T) \setminus L_{\beta+1}(T)$ for a unique $\beta < \xi$. If $\beta$ is even, $L_\beta(T) \cap T \subseteq L_{\beta+1}(T)$ implies $x \notin T$, i.e., $x \in S$ (and $r(\beta) = 0 \neq 1 = r(\xi)$, so $x \in D_\xi(\{A_\beta\})$); if $\beta$ is odd, $L_\beta(T) \setminus T \subseteq L_{\beta+1}(T)$ implies $x \in T$, i.e., $x \notin S$ (and $x \notin D_\xi(\{A_\beta\})$).
  Hence $S = D_\xi(\{A_\beta\}_{\beta < \xi}) \in \mathbf{\Sigma}^{-1}_\xi(W)$.

Finally, for an infinite limit ordinal $\lambda$ (which is even): if $L_\lambda(S) = \emptyset$, then by the alternating inclusion $L_\lambda(W \setminus S) = L_\lambda(S) = \emptyset$, so $H_\lambda(S) = L_{\lambda+1}(S) = \emptyset$ and $H_\lambda(W \setminus S) = L_{\lambda+1}(W \setminus S) = \emptyset$. Conversely, if $H_\lambda(S) = H_\lambda(W \setminus S) = \emptyset$ and there were $x \in L_\lambda(S) = L_\lambda(W \setminus S)$, then either $x \in S$ (giving $x \in L_{\lambda+1}(S) = \emptyset$) or $x \in W \setminus S$ (giving $x \in L_{\lambda+1}(W \setminus S) = \emptyset$), a contradiction. $\square$

### Lemma 2 (Open-Surjection Pullback Invariance)
Let $f : Y \to Z$ be any open continuous surjection between topological spaces. Then for every $S \subseteq Z$ and every ordinal $\xi < \omega_1$:
1. $f^{-1}(\overline{T}) = \overline{f^{-1}(T)}$ for every $T \subseteq Z$;
2. $f^{-1}(L_\xi(S)) = L_\xi(f^{-1}(S))$ and $f^{-1}(H_\xi(S)) = H_\xi(f^{-1}(S))$;
3. $S \in \mathbf{\Sigma}^{-1}_\xi(Z) \iff f^{-1}(S) \in \mathbf{\Sigma}^{-1}_\xi(Y)$, and identically for $\mathbf{\Pi}^{-1}_\xi$ and $\mathbf{\Delta}^{-1}_\xi$ ($\xi \ge 1$).

**Proof.**
(1) Since $f$ is continuous, $f^{-1}(\overline{T})$ is closed and contains $f^{-1}(T)$, so $\overline{f^{-1}(T)} \subseteq f^{-1}(\overline{T})$. Conversely, if $y \in f^{-1}(\overline{T})$ and $U \subseteq Y$ is an open neighborhood of $y$, then $f(U)$ is an open neighborhood of $f(y) \in \overline{T}$ (since $f$ is open), so $f(U) \cap T \neq \emptyset$, hence $U \cap f^{-1}(T) \neq \emptyset$; thus $y \in \overline{f^{-1}(T)}$.

(2) Transfinite induction on $\xi$: for $\xi = 0$, $f^{-1}(Z) = Y$. At $\xi \to \xi + 1$, using (1) and that $f^{-1}$ preserves $\cap$ and $\setminus$:
$$L_{\xi+1}(f^{-1}(S)) = \overline{f^{-1}(L_\xi(S) \mathbin{\star} S)} = f^{-1}(\overline{L_\xi(S) \mathbin{\star} S}) = f^{-1}(L_{\xi+1}(S)),$$
where $\star$ is $\cap$ for even $\xi$ and $\setminus$ for odd $\xi$. At limit $\lambda$, $f^{-1}(\bigcap_{\xi < \lambda} L_\xi(S)) = \bigcap_{\xi < \lambda} L_\xi(f^{-1}(S))$. The claim for $H_\xi$ follows immediately (using $f^{-1}(Z \setminus S) = Y \setminus f^{-1}(S)$).

(3) Since $f$ is surjective, $T = \emptyset \iff f^{-1}(T) = \emptyset$. Combine (2) with Lemma 1. $\square$

### Lemma 3 (Stabilization Kernel vs. $\mathbf{\Pi}^0_2$-Completeness of $\Delta_X$)
Let $X$ be a quasi-Polish space. Since $X \times X$ is second countable, the decreasing closed sequence $\{L_\xi(\Delta_X)\}_{\xi < \omega_1}$ stabilizes at some even ordinal $\xi_0 < \omega_1$; put $L^*(\Delta_X) = L_{\xi_0}(\Delta_X)$. Then the following are equivalent:
1. $L^*(\Delta_X) \neq \emptyset$;
2. For every $\xi < \omega_1$, $H_\xi(\Delta_X) \neq \emptyset$ (equivalently, $\Delta_X \notin \bigcup_{\xi < \omega_1} \mathbf{\Sigma}^{-1}_\xi(X \times X)$);
3. $\Delta_X \notin \mathbf{\Sigma}^0_2(X \times X)$.

**Proof.**
*(1) $\Leftrightarrow$ (2):* If $L^*(\Delta_X) = \emptyset$, then $L_{\xi_0+1}(\Delta_X) = \emptyset$ ($\xi_0$ even), so $H_{\xi_0}(\Delta_X) = \emptyset$. Conversely, if $H_\xi(\Delta_X) = \emptyset$ for some $\xi < \omega_1$, then either $\xi$ is even (so $L_{\xi+1}(\Delta_X) = \emptyset$) or $\xi$ is odd (so $L_{\xi+1}(\Delta_X^c) = \emptyset$, hence by alternating inclusion $L_{\xi+2}(\Delta_X) \subseteq L_{\xi+1}(\Delta_X^c) = \emptyset$); in either case $L^*(\Delta_X) = \emptyset$.

*(3) $\Rightarrow$ (2):* By definition, $\mathbf{\Sigma}^{-1}_\xi(X \times X) \subseteq \mathbf{\Delta}^0_2(X \times X) \subseteq \mathbf{\Sigma}^0_2(X \times X)$ for all $\xi < \omega_1$.

*(1) $\Rightarrow$ (3):* Suppose $L^* = L^*(\Delta_X) \neq \emptyset$ and suppose for contradiction that $\Delta_X \in \mathbf{\Sigma}^0_2(X \times X)$. Since $\xi_0$ is even and the sequence stabilized at $\xi_0$,
$$L^* = L_{\xi_0+1}(\Delta_X) = \overline{L^* \cap \Delta_X} \quad\text{and}\quad L^* = L_{\xi_0+2}(\Delta_X) = \overline{L^* \setminus \Delta_X}.$$
Thus both $L^* \cap \Delta_X$ and $L^* \setminus \Delta_X$ are dense in $L^*$. Since $L^*$ is a closed subspace of the quasi-Polish space $X \times X$ (a product of two $\mathbf{\Pi}^0_2$ subspaces of $P(\omega)$ is $\mathbf{\Pi}^0_2$ in $P(\omega) \times P(\omega) \cong P(\omega)$), $L^*$ is itself a non-empty quasi-Polish space, hence a **Baire space** (de Brecht 2013, *Quasi-Polish spaces*; every non-empty quasi-Polish space is a Baire space, since the image of any Baire space under an open continuous surjection is Baire — apply Proposition `\ref{adm}` to $L^*$!).

We show both $L^* \cap \Delta_X$ and $L^* \setminus \Delta_X$ are meager in $L^*$, contradicting Baire:
- First, write $\Delta_X = \bigcup_{m < \omega} (U_m \cap F_m)$ where $U_m$ is open and $F_m$ is closed in $X \times X$ (by Selivanov's Definition `\ref{d-bh}`, every finite Boolean combination of opens is a finite union of locally closed sets $U \cap F$). For each $m$, put $K_m = L^* \cap U_m \cap F_m \subseteq L^* \cap \Delta_X$. If a non-empty open set $V \subseteq L^*$ satisfies $V \subseteq \overline{K_m}$ (closure in $L^*$), then $V \cap U_m \neq \emptyset$ is open in $L^*$ and satisfies
  $$V \cap U_m \subseteq \overline{K_m} \cap U_m \subseteq (L^* \cap F_m) \cap U_m = K_m \subseteq L^* \cap \Delta_X,$$
  contradicting density of $L^* \setminus \Delta_X$ in $L^*$. Hence each $K_m$ is nowhere dense in $L^*$, so $L^* \cap \Delta_X = \bigcup_m K_m$ is meager in $L^*$.
- Second, fix a countable basis $\{B_n\}_{n < \omega}$ of $X$. Since $X$ is $T_0$,
  $$\Delta_X = \bigcap_{n < \omega} M_n, \qquad M_n = (B_n \times B_n) \cup \big((X \setminus B_n) \times (X \setminus B_n)\big).$$
  For each $n$, $M_n$ contains $\Delta_X$, so $L^* \cap M_n$ is dense in $L^*$. Its complement in $L^*$ is the disjoint union of two locally closed sets:
  $$L^* \setminus M_n = \big(L^* \cap (B_n \times (X \setminus B_n))\big) \cup \big(L^* \cap ((X \setminus B_n) \times B_n)\big).$$
  By the exact same argument as above, each locally closed set $L^* \cap (B_n \times (X \setminus B_n))$ and $L^* \cap ((X \setminus B_n) \times B_n)$ is nowhere dense in $L^*$ (if $V \subseteq \overline{L^* \cap U \cap F}$ is non-empty open in $L^*$, then $V \cap U$ is a non-empty open set contained in $L^* \cap U \cap F \subseteq L^* \setminus M_n$, contradicting density of $L^* \cap M_n$). Thus $L^* \setminus \Delta_X = \bigcup_n (L^* \setminus M_n)$ is meager in $L^*$.

Therefore $L^* = (L^* \cap \Delta_X) \cup (L^* \setminus \Delta_X)$ is meager in itself, contradicting the Baire category theorem. $\square$

*(Remark: the one-line proof that every quasi-Polish space is Baire follows directly from Selivanov's Proposition `\ref{adm}`: take an open continuous surjection $g : \mathcal{N} \to L^*$; if $L^* = \bigcup_k N_k$ with each $N_k$ nowhere dense in $L^*$, then each $g^{-1}(N_k)$ is nowhere dense in $\mathcal{N}$ because if $U \subseteq \overline{g^{-1}(N_k)} = g^{-1}(\overline{N_k})$ is non-empty open, then $g(U) \subseteq \overline{N_k}$ is non-empty open, contradiction; this contradicts that $\mathcal{N}$ is Baire.)*

### Theorem 1 (Exact Characterization of Every Wadge Class)
Let $X$ be a non-empty quasi-Polish space and let $\alpha : \mathcal{N} \to X$ be any admissible TR. Let $\langle \cdot, \cdot \rangle : \mathcal{N} \times \mathcal{N} \to \mathcal{N}$ be a homeomorphism.
1. For every ordinal $\xi < \omega_1$:
   - $E_\alpha \in \mathbf{\Sigma}^{-1}_\xi(\mathcal{N}) \iff \Delta_X \in \mathbf{\Sigma}^{-1}_\xi(X \times X) \iff H_\xi(\Delta_X) = \emptyset$;
   - $E_\alpha \in \mathbf{\Pi}^{-1}_\xi(\mathcal{N}) \iff \Delta_X \in \mathbf{\Pi}^{-1}_\xi(X \times X) \iff H_\xi(\Delta_X^c) = \emptyset$;
   - For $\xi \ge 1$: $E_\alpha \in \mathbf{\Delta}^{-1}_\xi(\mathcal{N}) \iff \Delta_X \in \mathbf{\Delta}^{-1}_\xi(X \times X) \iff H_\xi(\Delta_X) = H_\xi(\Delta_X^c) = \emptyset$ (and for infinite limit $\xi = \lambda$, $\iff L_\lambda(\Delta_X) = \emptyset$).
2. $E_\alpha$ is Wadge-complete in:
   - $\mathbf{\Sigma}^{-1}_\xi(\mathcal{N})$ ($\xi \ge 1$) $\iff H_\xi(\Delta_X) = \emptyset$ and $H_\xi(\Delta_X^c) \neq \emptyset$;
   - $\mathbf{\Pi}^{-1}_\xi(\mathcal{N})$ ($\xi \ge 0$) $\iff H_\xi(\Delta_X^c) = \emptyset$ and $H_\xi(\Delta_X) \neq \emptyset$;
   - $\mathbf{\Delta}^{-1}_{1+\xi}(\mathcal{N})$ ($\xi \ge 0$) $\iff H_{1+\xi}(\Delta_X) = H_{1+\xi}(\Delta_X^c) = \emptyset$, and for every $\eta < 1 + \xi$, $H_\eta(\Delta_X) \neq \emptyset$ and $H_\eta(\Delta_X^c) \neq \emptyset$ (for infinite limit $\xi = \lambda$: $\iff L_\lambda(\Delta_X) = \emptyset$ and $L_\eta(\Delta_X) \neq \emptyset$ for all $\eta < \lambda$);
   - $\mathbf{\Pi}^0_2(\mathcal{N})$ $\iff L^*(\Delta_X) \neq \emptyset \iff \Delta_X \notin \mathbf{\Sigma}^0_2(X \times X)$.

**Proof.** By Selivanov's Proposition `\ref{adm}`, $X$ admits an open continuous TR $\beta : \mathcal{N} \to X$ (which is automatically admissible). By Proposition `\ref{inv}`, $E_\alpha \equiv_W E_\beta$ in $\mathcal{N}$, so $E_\alpha$ and $E_\beta$ belong to the exact same levels $\mathbf{\Sigma}^{-1}_\xi, \mathbf{\Pi}^{-1}_\xi, \mathbf{\Delta}^{-1}_\xi, \mathbf{\Sigma}^0_2, \mathbf{\Pi}^0_2$.

The map $f : \mathcal{N} \to X \times X$ defined by $f(\langle a, b \rangle) = (\beta(a), \beta(b))$ is an open continuous surjection with $f^{-1}(\Delta_X) = E_\beta$. Part (1) follows immediately from Lemma 2(3) and Lemma 1.

For Part (2): in $\mathbf{\Pi}^0_2(\mathcal{N})$, by Wadge's lemma and the structure of $\mathbf{\Pi}^0_2(\mathcal{N})$ Wadge degrees (cited in `1304.1239v1.tex` L1634–1639):
- A set $A \in \mathbf{\Pi}^0_2(\mathcal{N})$ is Wadge-complete in $\mathbf{\Sigma}^{-1}_\xi$ iff $A \in \mathbf{\Sigma}^{-1}_\xi \setminus \mathbf{\Pi}^{-1}_\xi$, and in $\mathbf{\Pi}^{-1}_\xi$ iff $A \in \mathbf{\Pi}^{-1}_\xi \setminus \mathbf{\Sigma}^{-1}_\xi$ (if $B$ is $\mathbf{\Sigma}^{-1}_\xi$-complete and $B \not\le_W A$, Wadge's lemma yields $A \le_W \mathcal{N} \setminus B \in \mathbf{\Pi}^{-1}_\xi$, contradiction; thus $B \le_W A$, so $A \equiv_W B$).
- A set $A \in \mathbf{\Pi}^0_2(\mathcal{N})$ is Wadge-complete in $\mathbf{\Delta}^{-1}_{1+\xi}$ iff $A \in \mathbf{\Delta}^{-1}_{1+\xi}$ and $A \notin \bigcup_{\eta < 1+\xi} (\mathbf{\Sigma}^{-1}_\eta \cup \mathbf{\Pi}^{-1}_\eta)$ (for successor $1+\xi = \eta+1$, $A$ lies in the unique self-dual degree between $\mathbf{\Sigma}^{-1}_\eta, \mathbf{\Pi}^{-1}_\eta$ and $\mathbf{\Sigma}^{-1}_{\eta+1}, \mathbf{\Pi}^{-1}_{\eta+1}$; for infinite limit $\lambda = 1 + \lambda$, $L_\lambda(A) = \emptyset$ and zero-dimensionality of $\mathcal{N}$ gives a clopen partition $\{V_k\}_{k<\omega}$ with $L_{\eta_k}(A \cap V_k) = \emptyset$, $\eta_k < \lambda$, and $\sup_k \eta_k = \lambda$, placing $A$ in the unique self-dual limit degree $\mathbf{\Delta}^{-1}_\lambda$). Check the simplified condition for infinite limit $\lambda$: if $L_\lambda(\Delta_X) = \emptyset$ and $L_\eta(\Delta_X) \neq \emptyset$ for all $\eta < \lambda$, then for every $\eta < \lambda$, either $\eta$ is even (so $H_\eta(\Delta_X) = L_{\eta+1}(\Delta_X) \neq \emptyset$) or $\eta$ is odd (so $H_\eta(\Delta_X^c) = L_{\eta+1}(\Delta_X) \neq \emptyset$), AND by alternating inclusion $L_{\eta+2}(\Delta_X) \subseteq L_{\eta+1}(\Delta_X^c)$ and $L_{\eta+2}(\Delta_X^c) \subseteq L_{\eta+1}(\Delta_X)$, both $H_\eta(\Delta_X) \neq \emptyset$ and $H_\eta(\Delta_X^c) \neq \emptyset$ hold for all $\eta < \lambda$ (since $\eta + 2 < \lambda$!).
- For $\mathbf{\Pi}^0_2$-completeness: $E_\beta \in \mathbf{\Pi}^0_2(\mathcal{N})$ is $\mathbf{\Pi}^0_2$-complete iff $E_\beta \notin \mathbf{\Sigma}^0_2(\mathcal{N})$ iff $E_\beta \notin \bigcup_{\xi < \omega_1} \mathbf{\Sigma}^{-1}_\xi(\mathcal{N})$ (by the exact same structure of $\mathbf{\Pi}^0_2(\mathcal{N})$ Wadge degrees) iff $\forall \xi < \omega_1,\, H_\xi(\Delta_X) \neq \emptyset$ iff $L^*(\Delta_X) \neq \emptyset$ iff $\Delta_X \notin \mathbf{\Sigma}^0_2(X \times X)$ (by Lemma 3). $\square$

---

## 2. Explicit Separation-Axiom Characterizations of Low Levels (Theorem 2)

For any topological space $X$, let:
- $N_2(X) = \overline{\Delta_X} \setminus \Delta_X = \{(x, y) \in X \times X : x \neq y \text{ and } x, y \text{ have no disjoint open neighborhoods}\}$;
- $X' = \{x \in X : \{x\} \text{ is not open in } X\}$ (the closed Cantor–Bendixson derived set of non-isolated points of $X$).

### Theorem 2 (Low Levels)
For every non-empty quasi-Polish space $X$ and admissible TR $\alpha : \mathcal{N} \to X$:
1. $E_\alpha \in \mathbf{\Pi}^{-1}_0 \iff |X| = 1$.
2. $E_\alpha \in \mathbf{\Sigma}^{-1}_1 \iff E_\alpha \in \mathbf{\Delta}^{-1}_1 \iff X$ is discrete (hence at most countable); Wadge-complete in $\mathbf{\Delta}^{-1}_1$ iff $|X| \ge 2$ and $X$ is discrete.
3. $E_\alpha \in \mathbf{\Pi}^{-1}_1 \iff X$ is Hausdorff ($T_2$); Wadge-complete in $\mathbf{\Pi}^{-1}_1$ iff $X$ is a non-discrete Polish space.
4. $E_\alpha \in \mathbf{\Sigma}^{-1}_2 \iff N_2(X)$ is closed in $X \times X$ (equivalently, $\Delta_X$ is locally closed in $X \times X$). Every such $X$ is $T_1$.
5. $E_\alpha \in \mathbf{\Pi}^{-1}_2 \iff X'$ is Hausdorff ($T_2$) in the subspace topology.
6. $E_\alpha \in \mathbf{\Delta}^{-1}_2 \iff N_2(X)$ is closed in $X \times X$ **and** $X'$ is Hausdorff.

**Proof.**
(1) $H_0(\Delta_X^c) = \overline{\Delta_X^c} = \emptyset \iff \Delta_X = X^2 \iff |X| = 1$.

(2) $H_1(\Delta_X) = L_2(\Delta_X^c) = \emptyset \iff \overline{\Delta_X^c} \cap \Delta_X = \emptyset \iff \Delta_X$ is open in $X \times X$. For each $x \in X$, $(x, x) \in \Delta_X$ has an open neighborhood $U \times V \subseteq \Delta_X$, giving $U \cap V = \{x\}$ open; conversely, if every $\{x\}$ is open, $\Delta_X = \bigcup_x (\{x\} \times \{x\})$ is open (and $\Delta_X^c = \bigcup_{x \neq y} (\{x\} \times \{y\})$ is open, so $H_1(\Delta_X^c) = \emptyset$ as well). Second countability makes discrete $X$ countable.

(3) $H_1(\Delta_X^c) = L_2(\Delta_X) = \overline{\overline{\Delta_X} \setminus \Delta_X} = \emptyset \iff \overline{\Delta_X} = \Delta_X \iff \Delta_X$ is closed $\iff X$ is Hausdorff. Every countably based Hausdorff quasi-Polish space is Polish (since $\mathcal{N}$ maps openly onto $X$ and a Hausdorff space is completely metrizable if it is quasi-Polish, de Brecht 2013; conversely every Polish space is quasi-Polish). Non-discreteness excludes $\mathbf{\Pi}^{-1}_0$ and $\mathbf{\Delta}^{-1}_1$.

(4) $H_2(\Delta_X) = L_3(\Delta_X) = \overline{L_2(\Delta_X) \cap \Delta_X} = \emptyset$. Now $L_1(\Delta_X) = \overline{\Delta_X}$, so $L_1(\Delta_X) \setminus \Delta_X = N_2(X)$ and $L_2(\Delta_X) = \overline{N_2(X)}$. Thus $L_3(\Delta_X) = \emptyset \iff \overline{N_2(X)} \cap \Delta_X = \emptyset \iff \overline{N_2(X)} \subseteq \Delta_X^c$. Since $N_2(X) = \overline{\Delta_X} \setminus \Delta_X = \overline{\Delta_X} \cap \Delta_X^c$, we have $\overline{N_2(X)} \subseteq \overline{\Delta_X}$, so $\overline{N_2(X)} \subseteq \Delta_X^c \iff \overline{N_2(X)} = \overline{\Delta_X} \cap \Delta_X^c = N_2(X) \iff N_2(X)$ is closed in $X \times X$.
To see $X$ is $T_1$: suppose for contradiction that $x \neq y$ and $x \in \overline{\{y\}}$. Then $(x, y) \in \overline{\{(y, y)\}} \subseteq \overline{\Delta_X}$, so $(x, y) \in N_2(X)$; and $(x, x) \in \overline{\{(x, y)\}} \subseteq \overline{N_2(X)}$, contradicting $\overline{N_2(X)} \cap \Delta_X = \emptyset$.

(5) Since $2$ is even, $H_2(\Delta_X^c) = L_3(\Delta_X^c) = \overline{L_2(\Delta_X^c) \cap \Delta_X^c} = \overline{L_2(\Delta_X^c) \setminus \Delta_X}$.
First compute $L_2(\Delta_X^c) = \overline{\overline{\Delta_X^c} \cap \Delta_X}$. Claim: $\overline{\Delta_X^c} \cap \Delta_X = \Delta_{X'}$.
- If $x \notin X'$, then $\{x\}$ is open, so $\{x\} \times \{x\}$ is an open neighborhood of $(x, x)$ disjoint from $\Delta_X^c$; hence $(x, x) \notin \overline{\Delta_X^c}$.
- If $x \in X'$ and $U \times V$ is any open neighborhood of $(x, x)$, then $U \cap V$ is an open neighborhood of $x$, hence contains some $y \neq x$; then $(x, y) \in (U \times V) \cap \Delta_X^c$, so $(x, x) \in \overline{\Delta_X^c}$.
Therefore $L_2(\Delta_X^c) = \overline{\Delta_{X'}}$. Since $X'$ is closed in $X$ (its complement is the union of open singletons), $X' \times X'$ is closed in $X \times X$, so $\overline{\Delta_{X'}} \subseteq X' \times X'$. Thus
$$L_3(\Delta_X^c) = \emptyset \iff \overline{\Delta_{X'}} \setminus \Delta_X = \emptyset \iff \overline{\Delta_{X'}} = \Delta_{X'} \iff X' \text{ is Hausdorff}.$$

(6) Combine (4) and (5) via Theorem 1(1). $\square$

*(Completeness at level 2 follows immediately from Theorem 1(2) and Theorem 2: $\mathbf{\Sigma}^{-1}_2$-complete iff $N_2(X)$ is closed and $X'$ is not Hausdorff; $\mathbf{\Pi}^{-1}_2$-complete iff $X'$ is Hausdorff and $N_2(X)$ is not closed; $\mathbf{\Delta}^{-1}_2$-complete iff $N_2(X)$ is closed, $X'$ is Hausdorff, and $X$ is not Hausdorff.)*

---

## 3. Complete Realization & Collapse Dichotomy (Theorem 3)

### Theorem 3A (Collapse of $\mathbf{\Sigma}^{-1}_\lambda$ at Every Infinite Limit Ordinal)
Let $X$ be any first-countable (in particular, any quasi-Polish) topological space, and let $\lambda < \omega_1$ be any infinite limit ordinal. Then
$$\Delta_X \in \mathbf{\Sigma}^{-1}_\lambda(X \times X) \implies \Delta_X \in \mathbf{\Delta}^{-1}_\lambda(X \times X).$$
In particular, no quasi-Polish space has $E_\alpha$ Wadge-complete in $\mathbf{\Sigma}^{-1}_\lambda(\mathcal{N})$.

**Proof.** Since $\lambda$ is even, Lemma 1 gives $L_{\lambda+1}(\Delta_X) = \overline{L_\lambda(\Delta_X) \cap \Delta_X} = \emptyset$, so $L_\lambda(\Delta_X) \cap \Delta_X = \emptyset$.

Suppose for contradiction that there exists $(x, y) \in L_\lambda(\Delta_X)$. Fix a countable decreasing open neighborhood basis $W_0 \supseteq W_1 \supseteq \cdots$ of $x$ in $X$ and a strictly increasing sequence of even ordinals $\xi_0 < \xi_1 < \cdots$ with $\sup_{k < \omega} \xi_k = \lambda$. For each $k < \omega$, since $(x, y) \in L_\lambda(\Delta_X) \subseteq L_{\xi_k+1}(\Delta_X) = \overline{L_{\xi_k}(\Delta_X) \cap \Delta_X}$ and $W_k \times X$ is an open neighborhood of $(x, y)$, there exists $z_k \in W_k$ such that $(z_k, z_k) \in L_{\xi_k}(\Delta_X)$.

Now let $\xi < \lambda$ be arbitrary and let $U \times V$ be any basic open neighborhood of $(x, x)$ in $X \times X$. Then $U \cap V$ is an open neighborhood of $x$, so there exists $k_0 < \omega$ with $W_{k_0} \subseteq U \cap V$. Choose $k \ge k_0$ such that $\xi_k \ge \xi$. Then $(z_k, z_k) \in (U \times V) \cap L_{\xi_k}(\Delta_X) \subseteq (U \times V) \cap L_\xi(\Delta_X)$. Since $L_\xi(\Delta_X)$ is closed, $(x, x) \in L_\xi(\Delta_X)$. As $\xi < \lambda$ was arbitrary, $(x, x) \in \bigcap_{\xi < \lambda} L_\xi(\Delta_X) = L_\lambda(\Delta_X)$, contradicting $L_\lambda(\Delta_X) \cap \Delta_X = \emptyset$.

Hence $L_\lambda(\Delta_X) = \emptyset$, so by Lemma 1(3), $\Delta_X \in \mathbf{\Delta}^{-1}_\lambda(X \times X)$. $\square$

### Theorem 3B (Realization of Every Remaining Wadge Degree in $\mathbf{\Pi}^0_2(\mathcal{N})$)
Every Wadge degree of $\mathbf{\Pi}^0_2(\mathcal{N})$ other than $\mathbf{\Sigma}^{-1}_0$, $\mathbf{\Sigma}^{-1}_1$, and $\mathbf{\Sigma}^{-1}_\lambda$ (for infinite limit ordinals $\lambda < \omega_1$) is realized as the Wadge degree of $E_\alpha$ for an explicit quasi-Polish space $X$.

#### Building Blocks and Quasi-Polishness
In every embedding below, $I$ is a countable index set and $P(I)$ has the Scott topology (basic opens $\{S \subseteq I : F \subseteq S\}$ for finite $F \subseteq I$). Under Selivanov's Definition `\ref{d-bh}`, every set of the form $C \cup U$ ($C$ closed, $U$ open) is a finite Boolean combination of opens, hence in $\mathbf{\Pi}^0_2(P(I))$, and any countable intersection of $\mathbf{\Pi}^0_2$ sets is $\mathbf{\Pi}^0_2$. Thus a subspace of $P(I)$ defined by countably many conditions of the form "$\neg\bigwedge_{i \in F} (i \in S) \lor \bigvee_{j \in J} (j \in S)$" (for finite $F$ and countable $J$), "$\neg(i \in S)$", or "$i \in S \to S = x_0$" (since a singleton $\{x_0\} = \bigcap_{j \in x_0} \{j \in S\} \cap \bigcap_{j \notin x_0} \{j \notin S\}$ is $\mathbf{\Pi}^0_2$) is $\mathbf{\Pi}^0_2$ in $P(I)$, hence quasi-Polish.

1. **Reverse ordinal $P_\alpha = (\alpha + 1, \ge)$** ($\alpha < \omega_1$): open sets are $\emptyset$ and $\{\beta \le \alpha : \beta < \gamma\}$ ($\gamma \le \alpha + 1$); $0$ is top (most open) and $\alpha$ is bottom (closed). Embed into $P(\alpha)$ via $\beta \mapsto \{\gamma < \alpha : \beta \le \gamma\}$; the image consists of all upper sets of $(\alpha, <)$, cut out by $\bigcap_{\gamma_1 < \gamma_2 < \alpha} (\{\gamma_1 \notin S\} \cup \{\gamma_2 \in S\}) \in \mathbf{\Pi}^0_2$. (Every upper set of $(\alpha, <)$ is either $\emptyset$, giving $\alpha$, or has a least element $\beta < \alpha$.)
2. **Two-limit sequence $S_2 = \mathbb{N} \cup \{\infty_1, \infty_2\}$**: basic opens are $\{n\}$ ($n \in \mathbb{N}$) and $\{\infty_r\} \cup \{k \in \mathbb{N} : k \ge N\}$ ($r \in \{1, 2\}, N \in \mathbb{N}$). Special case of $S_2[P_\lambda]$ below (without the $(k, \gamma)$ coordinates).
3. **Discrete $2 = \{0, 1\}$** and **Cantor space $2^\omega$**: Polish, hence quasi-Polish.
4. **Finite products $Y \times Z$** and **countable disjoint unions $\bigsqcup_{n < \omega} Y_n$**: closed under $\mathbf{\Pi}^0_2$ embeddings (product via $P(I_Y \sqcup I_Z)$; disjoint union via $P(\mathbb{N} \sqcup \bigsqcup_n I_{Y_n})$ mapping $y \in Y_n$ to $\{n\} \cup \phi_n(y)$, cut out by $\bigcup_n \{n \in S\}$, pairwise $\neg(n \in S \wedge m \in S)$, $(j \in S \to n \in S)$ for $j \in I_{Y_n}$, and $(n \notin S \lor (S \cap I_{Y_n}) \in \phi_n(Y_n))$).
5. **Top-point extension $Y^\top = Y \cup \{\top\}$** ($Y \neq \emptyset$ quasi-Polish): opens are $\emptyset$, $\{\top\}$, and $U \cup \{\top\}$ for open $U \subseteq Y$ ($Y$ is closed, $\top$ is open and above all of $Y$). Embed into $P(I_Y \sqcup \{*\})$ via $y \mapsto \phi(y)$ and $\top \mapsto I_Y \cup \{*\}$. Image is cut out by $(* \notin S \lor S = I_Y \cup \{*\}) \wedge (* \in S \lor S \in \phi(Y)) \in \mathbf{\Pi}^0_2$.
6. **Ordinal-prefix shift $Y_\lambda = \lambda \sqcup Y$** ($\lambda \ge \omega$ limit, $Y \neq \emptyset$ quasi-Polish): basic opens are $\emptyset$, $\{\beta < \lambda : \beta \le \delta\}$ ($\delta < \lambda$), and $U \cup \lambda$ ($U \subseteq Y$ open). Embed into $P(I_Y \sqcup \lambda \sqcup \{*\})$ via $y \mapsto \phi(y)$ (disjoint from $\lambda$ and $\{*\}$) and $\beta \mapsto I_Y \cup \{*\} \cup \{\gamma : \beta \le \gamma < \lambda\}$. Check every basic open $\{F \subseteq S\}$: if $F = \emptyset$, it hits $Y_\lambda$; if $* \in F$, it hits $\{\beta < \lambda : \beta \le \min(F \cap \lambda)\}$ (or $\lambda$ if $F \cap \lambda = \emptyset$); if $* \notin F, F \cap I_Y = \emptyset, F \cap \lambda \neq \emptyset$, it hits $\{\beta < \lambda : \beta \le \min(F \cap \lambda)\}$; if $* \notin F$ and $F \cap I_Y \neq \emptyset$ and $F \cap \lambda = \emptyset$, it hits $\lambda \cup \{y : F \cap I_Y \subseteq \phi(y)\}$; if $* \notin F, F \cap I_Y \neq \emptyset, F \cap \lambda \neq \emptyset$, it hits $\{\beta < \lambda : \beta \le \min(F \cap \lambda)\}$. Image is cut out by:
   - $* \in S \to \big(I_Y \subseteq S \wedge (\exists \gamma < \lambda,\, \gamma \in S) \wedge \forall \gamma_1 < \gamma_2 < \lambda\,(\gamma_1 \in S \to \gamma_2 \in S)\big)$,
   - $* \notin S \to \big(\forall \gamma < \lambda,\, \gamma \notin S \wedge S \cap I_Y \in \phi(Y)\big)$,
   each a countable intersection of sets of the form $C \cup U$ or $C \cup \mathbf{\Pi}^0_2$, hence $\mathbf{\Pi}^0_2$.
7. **Limit two-limit sequence $S_2[P_\lambda] = (\mathbb{N} \times P_\lambda) \cup \{a, b\}$** ($\lambda \ge \omega$ limit): basic opens are $\{k\} \times \{\beta \le \lambda : \beta \le \delta\}$ ($k \in \mathbb{N}, \delta \le \lambda$) and $\{r\} \cup (\{k \in \mathbb{N} : k \ge N\} \times P_\lambda)$ ($r \in \{a, b\}, N \in \mathbb{N}$). Embed into $P(I)$ with $I = \mathbb{N} \sqcup (\mathbb{N} \times \lambda) \sqcup \{s_a, s_b\} \sqcup \{t_N : N \in \mathbb{N}\}$ via:
   - $\phi(k, \beta) = \{k\} \cup \{(k, \gamma) : \beta \le \gamma < \lambda\} \cup \{t_N : N \le k\} \cup \{s_a, s_b\}$,
   - $\phi(a) = \{s_a\} \cup \{t_N : N \in \mathbb{N}\}$,
   - $\phi(b) = \{s_b\} \cup \{t_N : N \in \mathbb{N}\}$.
   Basic opens $\{F \subseteq S\}$ match verbatim: if $s_a, s_b \in F$ and $F$ contains no $k$ or $(k, \gamma)$, it hits $\bigcup_{k \ge N} P_\lambda^{(k)}$; if $s_a \in F, s_b \notin F$ and no $k, (k, \gamma) \in F$, it hits $\{a\} \cup \bigcup_{k \ge N} P_\lambda^{(k)}$ (symmetrically for $s_b$); if $k$ or $(k, \gamma) \in F$, it hits a basic open in $P_\lambda^{(k)}$ (or $\emptyset$ if conflicting $m \neq k$ or $t_N$ with $N > k$). Image is cut out by the $\mathbf{\Pi}^0_2$ conditions:
   - (A) $s_a \in S \lor s_b \in S$;
   - (B) $s_a \notin S \to S = \phi(b)$; (C) $s_b \notin S \to S = \phi(a)$;
   - (D) $(s_a \in S \wedge s_b \in S) \to \exists k \in \mathbb{N},\, k \in S$;
   - (E) $\forall k \neq m,\, \neg(k \in S \wedge m \in S)$;
   - (F) $\forall k, \gamma,\, (k, \gamma) \in S \to k \in S$;
   - (G) $\forall k, \gamma_1 < \gamma_2 < \lambda,\, (k, \gamma_1) \in S \to (k, \gamma_2) \in S$;
   - (H) $\forall k, N$: $k \in S \to t_N \in S$ ($N \le k$), and $k \in S \to t_N \notin S$ ($N > k$).
   If $s_a \notin S$, (A)+(B) force $S = \phi(b)$; if $s_b \notin S$, (A)+(C) force $S = \phi(a)$; if $s_a, s_b \in S$, (D)+(E) yield a unique $k$, (F) and (H) fix all coordinates outside $\{k\} \times \lambda$, and (G) forces $\{\gamma < \lambda : (k, \gamma) \in S\}$ to be an upper set of $(\lambda, <)$, hence either $\emptyset$ ($\beta = \lambda$) or $\{\gamma : \beta \le \gamma < \lambda\}$ ($\beta < \lambda$).
8. **Vertical naturals $(\omega + 1, \text{Scott})$**: embed into $P(\omega)$ as $\{\emptyset, \{0\}, \{0,1\}, \dots, \omega\} = \bigcap_{n < \omega} (\{n+1 \notin S\} \cup \{n \in S\})$ ($\mathbf{\Pi}^0_2$ in $P(\omega)$, hence quasi-Polish).

#### Exact Residue Lemmas for the Functors

- **Functor 1 ($Z \mapsto Z \times 2^\omega$, any non-empty $Z$):** Since $\Delta_{2^\omega}$ is closed and nowhere dense in $(2^\omega)^2$ (so $\Delta_{2^\omega}^c$ is dense in $(2^\omega)^2$), induction on $m \ge 1$ gives:
  $$L_m(\Delta_{Z \times 2^\omega}) = L_m(\Delta_Z) \times \Delta_{2^\omega}, \qquad L_{m+1}(\Delta_{Z \times 2^\omega}^c) = L_m(\Delta_Z) \times \Delta_{2^\omega}.$$
  *(Check: $L_1(\Delta) = \overline{\Delta_Z \times \Delta_{2^\omega}} = L_1(\Delta_Z) \times \Delta_{2^\omega}$; for $m \ge 1$ odd, $(L_m(\Delta_Z) \times \Delta_{2^\omega}) \setminus (\Delta_Z \times \Delta_{2^\omega}) = (L_m(\Delta_Z) \setminus \Delta_Z) \times \Delta_{2^\omega}$, whose closure is $L_{m+1}(\Delta_Z) \times \Delta_{2^\omega}$; for $m \ge 2$ even, intersection with $\Delta$ gives $(L_m(\Delta_Z) \cap \Delta_Z) \times \Delta_{2^\omega}$, closure $L_{m+1}(\Delta_Z) \times \Delta_{2^\omega}$. For $\Delta^c$: $L_1(\Delta^c) = \overline{\Delta^c} = Z^2 \times (2^\omega)^2$ because $\Delta_{2^\omega}^c$ is dense in $(2^\omega)^2$, so $L_2(\Delta^c) = \overline{\Delta_Z \times \Delta_{2^\omega}} = L_1(\Delta_Z) \times \Delta_{2^\omega}$; then the identical induction yields $L_{m+1}(\Delta^c) = L_m(\Delta_Z) \times \Delta_{2^\omega}$ for all $m \ge 1$.)*

- **Functor 2 ($Z \mapsto Z^\top$, any non-empty $Z$):** Since $\{(\top, \top)\}$ is open and lies above every point of $(Z^\top)^2$, and $Z$ is closed in $Z^\top$:
  - $L_1(\Delta_{Z^\top}) = (Z^\top)^2$, $L_2(\Delta_{Z^\top}) = (Z^\top)^2 \setminus \{(\top, \top)\}$ (every $(z, z)$ lies below $(z, \top) \in \Delta^c$);
  - $L_1(\Delta_{Z^\top}^c) = (Z^\top)^2 \setminus \{(\top, \top)\}$;
  - $L_3(\Delta_{Z^\top}) = L_2(\Delta_{Z^\top}^c) = \overline{\Delta_Z} = L_1(\Delta_Z)$, and by induction on $m \ge 1$:
  $$L_{m+2}(\Delta_{Z^\top}) = L_m(\Delta_Z), \qquad L_{m+1}(\Delta_{Z^\top}^c) = L_m(\Delta_Z).$$

- **Functor 3 ($Y \mapsto Y_\lambda$, any infinite limit $\lambda < \omega_1$, any non-empty $Y$):** For $\alpha \le \lambda$, set $S_\alpha = (\{\beta < \lambda : \beta \ge \alpha\} \cup Y)^2$, which is closed in $Y_\lambda^2$ (its complement uses the open set $\{\beta < \alpha\}$). By transfinite induction on $\alpha < \lambda$:
  - $L_{2\alpha+1}(\Delta_{Y_\lambda}) = S_\alpha$, $L_{2\alpha+2}(\Delta_{Y_\lambda}) = S_\alpha \setminus \{(\alpha, \alpha)\}$ (as $\{(\alpha, \alpha)\}$ is open in $S_\alpha$ and in $\Delta$, while every $(u, u)$ with $u \in S_\alpha \setminus \{(\alpha, \alpha)\}$ lies below $(u, \alpha) \in S_\alpha \setminus \Delta$, and $(\alpha+1, \alpha+1) \in S_{\alpha+1} \cap \Delta$ lies above all of $S_{\alpha+1}$);
  - $L_{2\alpha+1}(\Delta_{Y_\lambda}^c) = S_\alpha \setminus \{(\alpha, \alpha)\}$, $L_{2\alpha+2}(\Delta_{Y_\lambda}^c) = S_{\alpha+1}$;
  - At every limit ordinal $\mu \le \lambda$, $L_\mu(\Delta_{Y_\lambda}) = L_\mu(\Delta_{Y_\lambda}^c) = \bigcap_{\alpha < \mu} S_\alpha = S_\mu$.
  At $\mu = \lambda$, $S_\lambda = Y \times Y$ (closed in $Y_\lambda^2$). Hence $L_{\lambda+1}(\Delta_{Y_\lambda}) = \overline{Y^2 \cap \Delta_Y} = L_1(\Delta_Y)$, and since $\lambda$ is even, induction on $m$ gives:
  $$L_{\lambda+m}(\Delta_{Y_\lambda}) = L_m(\Delta_Y) \quad (m \ge 1), \qquad L_{\lambda+m}(\Delta_{Y_\lambda}^c) = L_m(\Delta_Y^c) \quad (m \ge 0).$$
  Consequently, $H_{\lambda+m}(\Delta_{Y_\lambda}) = H_m(\Delta_Y)$ and $H_{\lambda+m}(\Delta_{Y_\lambda}^c) = H_m(\Delta_Y^c)$ for all $m \ge 0$, while $L_\xi(\Delta_{Y_\lambda}) \supseteq Y^2 \neq \emptyset$ and $L_\xi(\Delta_{Y_\lambda}^c) \supseteq Y^2 \neq \emptyset$ for all $\xi \le \lambda$.

- **Functor 4 (Disjoint union $A \sqcup B$):** Since $A \times B$ and $B \times A$ are clopen and disjoint from $\Delta_{A \sqcup B}$, they vanish in $L_1(\Delta)$ and $L_2(\Delta^c)$, so $L_\xi(\Delta_{A \sqcup B}) = L_\xi(\Delta_A) \cup L_\xi(\Delta_B)$ ($\xi \ge 1$) and $L_\xi(\Delta_{A \sqcup B}^c) = L_\xi(\Delta_A^c) \cup L_\xi(\Delta_B^c)$ ($\xi \ge 2$).

#### Verification of Every Witness Family

1. **Reverse ordinals $P_\alpha$ ($\alpha < \omega_1$):** Let $T_\beta = \{\gamma \le \alpha : \gamma \ge \beta\}^2$ (closed in $P_\alpha^2$). By the exact same calculation as Functor 3 (with $Y = \{\alpha\}$):
   - For all $\beta < \alpha$: $L_{2\beta+1}(\Delta_{P_\alpha}) = T_\beta$, $L_{2\beta+2}(\Delta_{P_\alpha}) = T_\beta \setminus \{(\beta, \beta)\}$, $L_{2\beta+1}(\Delta_{P_\alpha}^c) = T_\beta \setminus \{(\beta, \beta)\}$, $L_{2\beta+2}(\Delta_{P_\alpha}^c) = T_{\beta+1}$.
   - For every limit $\mu \le \alpha$: $L_\mu(\Delta_{P_\alpha}) = L_\mu(\Delta_{P_\alpha}^c) = T_\mu$.
   - Writing $\alpha = \lambda + k$ ($\lambda = 0$ or infinite limit, $k < \omega$), note $2\alpha = \lambda + 2k$:
     - $L_{\lambda+2k}(\Delta_{P_\alpha}^c) = \{(\alpha, \alpha)\}$ (if $\alpha > 0$), while $L_{\lambda+2k}(\Delta_{P_\alpha}) = \{(\lambda, \lambda)\}$ if $k = 0$ ($\alpha = \lambda > 0$) and $L_{\lambda+2k}(\Delta_{P_\alpha}) = T_{\alpha-1} \setminus \{(\alpha - 1, \alpha - 1)\} = \{(\alpha - 1, \alpha), (\alpha, \alpha - 1), (\alpha, \alpha)\}$ if $k \ge 1$ (since $L_{\lambda+2k}(\Delta_{P_\alpha}) \cap \Delta_{P_\alpha} = \{(\alpha, \alpha)\}$ in both cases);
     - $L_{\lambda+2k+1}(\Delta_{P_\alpha}) = \{(\alpha, \alpha)\} \neq \emptyset$, $L_{\lambda+2k+2}(\Delta_{P_\alpha}) = \emptyset$;
     - $L_{\lambda+2k+1}(\Delta_{P_\alpha}^c) = \emptyset$.
   - Since $\lambda + 2k$ is even: $H_{\lambda+2k}(\Delta_{P_\alpha}^c) = \emptyset$ and $H_{\lambda+2k}(\Delta_{P_\alpha}) \neq \emptyset$ (and for $\alpha > 0$, all earlier $H_\eta$ are non-empty).
   - **Result:** $P_0$ is $\mathbf{\Pi}^{-1}_0$-complete; $P_{k+1}$ is $\mathbf{\Pi}^{-1}_{2k+2}$-complete ($k \ge 0$); $P_\lambda$ is $\mathbf{\Pi}^{-1}_\lambda$-complete ($\lambda \ge \omega$ limit).

2. **Products $S_2 \times P_k$ ($k \ge 0$):** Write $S_2^2$ with distinguished closed subsets $P = \{(\infty_1, \infty_2), (\infty_2, \infty_1)\}$, $D_\infty = \{(\infty_1, \infty_1), (\infty_2, \infty_2)\}$, and $Q = \Delta_{S_2} \cup P = \overline{\Delta_{S_2}}$. Put $R_j = \{p \in P_k : p \ge j\}^2$ for $0 \le j \le k$, and $R_{k+1} = \emptyset$. Identifying $(S_2 \times P_k)^2 \cong S_2^2 \times P_k^2$, we prove by induction on $0 \le j \le k$:
   - $L_{2j+1}(\Delta) = Q \times R_j$ and $L_{2j+2}(\Delta) = (P \times R_j) \cup (Q \times (R_j \setminus \{(j, j)\}))$.
     *(Base: $\overline{\Delta_{S_2} \times \Delta_{P_k}} = Q \times R_0$, since $(0,0)$ lies above all of $P_k^2$. Even step: $(Q \times R_j) \setminus \Delta = (P \times R_j) \cup (\Delta_{S_2} \times (R_j \setminus \Delta_{P_k}))$; $P \times R_j$ is closed; the closure of $R_j \setminus \Delta_{P_k}$ in $P_k^2$ is $R_j \setminus \{(j, j)\}$, so the closure of the second term is $Q \times (R_j \setminus \{(j, j)\})$. Odd step: intersecting with $\Delta$ leaves $\Delta_{S_2} \times \Delta_{\{p \ge j+1\}}$, whose closure is $Q \times R_{j+1}$, or $\emptyset$ if $j = k$.)*
     At $j = k$: $L_{2k+2}(\Delta) = P \times \{(k, k)\} \neq \emptyset$ and $L_{2k+3}(\Delta) = \emptyset$.
   - $L_1(\Delta^c) = (S_2^2 \times (R_0 \setminus \{(0,0)\})) \cup ((S_2^2 \setminus \{(n,n):n\in\mathbb{N}\}) \times \{(0,0)\})$, and in general for $0 \le j \le k$:
     $$L_{2j+2}(\Delta^c) = (Q \times R_{j+1}) \cup (D_\infty \times R_j),$$
     $$L_{2j+3}(\Delta^c) = (P \times R_{j+1}) \cup \big(Q \times (R_{j+1} \setminus \{(j+1, j+1)\})\big) \cup \big(D_\infty \times (R_j \setminus \{(j, j)\})\big).$$
     *(Base $j = 0$: in $L_1(\Delta^c)$, every $(n, n, 0, 0)$ is open in $\Delta$ and thus excluded, while every $(\infty_r, \infty_r, 0, 0)$ is a limit of $(\infty_r, m, 0, 0) \in \Delta^c$, and every $(s_1, s_2, a, b)$ with $(a, b) \neq (0, 0)$ lies below $(s_1, s_2, a, 0)$ or $(s_1, s_2, 0, b)$ in $\Delta^c$ (or is in $\Delta^c$). Intersecting with $\Delta$ yields $(\Delta_{S_2} \times \Delta_{\{p \ge 1\}}) \cup (D_\infty \times \{(0,0)\})$; the closure of the first term is $Q \times R_1$, and the closure of the second term is $D_\infty \times R_0$ (since $(0, 0)$ lies above all of $R_0$, and $D_\infty$ is closed in $S_2^2$). Removing $\Delta$ from $(Q \times R_{j+1}) \cup (D_\infty \times R_j)$ gives $(P \times R_{j+1}) \cup (\Delta_{S_2} \times (R_{j+1} \setminus \Delta_{P_k})) \cup (D_\infty \times (R_j \setminus \Delta_{P_k}))$; taking closures yields $L_{2j+3}(\Delta^c)$ because $\overline{R_j \setminus \Delta_{P_k}} = R_j \setminus \{(j, j)\}$ and $\overline{\Delta_{S_2} \times (R_{j+1} \setminus \Delta_{P_k})} = Q \times (R_{j+1} \setminus \{(j+1, j+1)\})$. Finally, intersecting $L_{2j+3}(\Delta^c)$ with $\Delta$ gives $(\Delta_{S_2} \times \Delta_{\{p \ge j+2\}}) \cup (D_\infty \times \Delta_{\{p \ge j+1\}})$, whose closure is $(Q \times R_{j+2}) \cup (D_\infty \times R_{j+1}) = L_{2(j+1)+2}(\Delta^c)$. At $j = k$, since $R_{k+1} = \emptyset$ and $R_k = \{(k, k)\}$, all three terms in $L_{2k+3}(\Delta^c)$ are $\emptyset$, while $L_{2k+2}(\Delta^c) = D_\infty \times \{(k, k)\} \neq \emptyset$.)*
   - Thus $H_{2k+2}(\Delta) = L_{2k+3}(\Delta) = \emptyset$, $H_{2k+2}(\Delta^c) = L_{2k+3}(\Delta^c) = \emptyset$, while $H_{2k+1}(\Delta) = L_{2k+2}(\Delta^c) \neq \emptyset$ and $H_{2k+1}(\Delta^c) = L_{2k+2}(\Delta) \neq \emptyset$.
   - **Result:** $S_2 \times P_k$ is $\mathbf{\Delta}^{-1}_{2k+2}$-complete for all $k \ge 0$.

3. **All finite levels ($k \ge 0$) via Functors 1, 2, 4:**
   - **$2$ (discrete):** $\mathbf{\Delta}^{-1}_1$-complete (Theorem 2(2)).
   - **$P_k \times 2^\omega$:** by Functor 1 applied to $P_k$, $L_{2k+1}(\Delta) \neq \emptyset$, $L_{2k+2}(\Delta) = \emptyset$, $L_{2k+2}(\Delta^c) \neq \emptyset$, $L_{2k+3}(\Delta^c) = \emptyset$. Thus $H_{2k+1}(\Delta^c) = \emptyset$, $H_{2k+1}(\Delta) \neq \emptyset$: **$\mathbf{\Pi}^{-1}_{2k+1}$-complete**.
   - **$S_2 \times P_k \times 2^\omega$:** by Functor 1 applied to $S_2 \times P_k$, $L_{2k+2}(\Delta) \neq \emptyset$, $L_{2k+3}(\Delta) = \emptyset$, $L_{2k+3}(\Delta^c) \neq \emptyset$, $L_{2k+4}(\Delta^c) = \emptyset$. Thus $H_{2k+2}(\Delta) = \emptyset$, $H_{2k+2}(\Delta^c) \neq \emptyset$: **$\mathbf{\Sigma}^{-1}_{2k+2}$-complete**.
   - **$(S_2 \times P_k)^\top$:** by Functor 2 applied to $S_2 \times P_k$, $L_{2k+4}(\Delta) \neq \emptyset$, $L_{2k+5}(\Delta) = \emptyset$, $L_{2k+3}(\Delta^c) \neq \emptyset$, $L_{2k+4}(\Delta^c) = \emptyset$. Thus $H_{2k+3}(\Delta) = \emptyset$, $H_{2k+3}(\Delta^c) \neq \emptyset$: **$\mathbf{\Sigma}^{-1}_{2k+3}$-complete**.
   - **$P_{k+1} \sqcup (S_2 \times P_k \times 2^\omega)$:** by Functor 4, $L_{2k+3}(\Delta) \neq \emptyset$, $L_{2k+3}(\Delta^c) \neq \emptyset$, and $L_{2k+4}(\Delta) = L_{2k+4}(\Delta^c) = \emptyset$. Thus $H_{2k+3}(\Delta) = H_{2k+3}(\Delta^c) = \emptyset$ and $H_{2k+2}(\Delta), H_{2k+2}(\Delta^c) \neq \emptyset$: **$\mathbf{\Delta}^{-1}_{2k+3}$-complete**.

4. **All infinite limit levels ($\lambda \ge \omega$ limit):**
   - **$\mathbf{\Delta}^{-1}_\lambda$:** pick $\alpha_0 < \alpha_1 < \cdots$ with $\sup_n \alpha_n = \lambda$, and let $X = \bigsqcup_{n < \omega} P_{\alpha_n}$. By Functor 4 and (1), for every $\eta < \lambda$ there is $n$ with $\eta < 2\alpha_n$, so $L_\eta(\Delta_X) \neq \emptyset$; and for every $n$, $L_\lambda(\Delta_X) \cap P_{\alpha_n}^2 = L_\lambda(\Delta_{P_{\alpha_n}}) = \emptyset$ (since $2\alpha_n + 2 < \lambda$), while cross terms vanish in $L_1(\Delta_X)$. Thus $L_\lambda(\Delta_X) = \emptyset$: **$\mathbf{\Delta}^{-1}_\lambda$-complete**.
   - **$\mathbf{\Pi}^{-1}_\lambda$:** $P_\lambda$ (from (1)).
   - **$\mathbf{\Delta}^{-1}_{\lambda+1}$:** $2_\lambda$ (by Functor 3 applied to $2$, since $L_1(\Delta_2) = \Delta_2 \neq \emptyset$, $L_1(\Delta_2^c) = \Delta_2^c \neq \emptyset$, and $L_2(\Delta_2) = L_2(\Delta_2^c) = \emptyset$).
   - **$\mathbf{\Sigma}^{-1}_{\lambda+1}$:** $X = S_2[P_\lambda]$. Put $z_k = (k, \lambda) \in P_\lambda^{(k)}$.
     - Cross terms $P_\lambda^{(k)} \times P_\lambda^{(m)}$ ($k \neq m$) are clopen and disjoint from $\Delta_X$, hence vanish in $L_1(\Delta_X)$ and $L_2(\Delta_X^c)$.
     - For any $r \in \{a, b\}$ and $y \in P_\lambda^{(k)}$, the open set $(\{r\} \cup \bigcup_{m > k} P_\lambda^{(m)}) \times P_\lambda^{(k)}$ is disjoint from $\Delta_X$, so $(r, y)$ (and symmetrically $(y, r)$) vanishes in $L_1(\Delta_X)$ and $L_2(\Delta_X^c)$.
     - Each $P_\lambda^{(k)} \times P_\lambda^{(k)}$ is clopen in $X^2$, so for all $\xi \le \lambda$, $L_\xi(\Delta_X) \cap (P_\lambda^{(k)})^2 = L_\xi(\Delta_{P_\lambda})$ and $L_\xi(\Delta_X^c) \cap (P_\lambda^{(k)})^2 = L_\xi(\Delta_{P_\lambda}^c)$; at $\xi = \lambda$ both equal $\{(z_k, z_k)\}$.
     - Every open neighborhood of any $(p, q) \in \{a, b\}^2$ contains $(z_m, z_m)$ for all sufficiently large $m$; since $(z_m, z_m) \in L_\xi(\Delta_X) \cap L_\xi(\Delta_X^c)$ for all $\xi \le \lambda$, we get $\{a, b\}^2 \subseteq L_\lambda(\Delta_X) \cap L_\lambda(\Delta_X^c)$.
     - Hence $L_\lambda(\Delta_X) = L_\lambda(\Delta_X^c) = Z := \{(z_k, z_k) : k \in \mathbb{N}\} \cup \{a, b\}^2$. (Indeed $Z$ is closed: points with a coordinate $(k, \beta)$, $\beta < \lambda$, are separated by $\{(k, \gamma) : \gamma \le \beta\}$; pairs $(z_k, z_m)$ with $k \neq m$ by $P_\lambda^{(k)} \times P_\lambda^{(m)}$; pairs $(z_k, r)$ by $P_\lambda^{(k)} \times (\{r\} \cup \bigcup_{m > k} P_\lambda^{(m)})$.)
     - Also $\{(a, b), (b, a)\}$ is closed in $X^2$ (its complement is covered by $(X \setminus \{a, b\}) \times X$, $X \times (X \setminus \{a, b\})$, $(\{a\} \cup \bigcup_k P_\lambda^{(k)})^2$, and $(\{b\} \cup \bigcup_k P_\lambda^{(k)})^2$).
     - Therefore ($\lambda$ even, $\lambda + 1$ odd):
       - $L_{\lambda+1}(\Delta_X) = \overline{Z \cap \Delta_X} = \overline{\{(z_k, z_k)\} \cup \{(a, a), (b, b)\}} = Z$;
       - $L_{\lambda+2}(\Delta_X) = \overline{Z \setminus \Delta_X} = \overline{\{(a, b), (b, a)\}} = \{(a, b), (b, a)\} \neq \emptyset$;
       - $L_{\lambda+1}(\Delta_X^c) = \overline{Z \cap \Delta_X^c} = \{(a, b), (b, a)\} \neq \emptyset$;
       - $L_{\lambda+2}(\Delta_X^c) = \overline{\{(a, b), (b, a)\} \cap \Delta_X} = \emptyset$.
     - Thus $H_{\lambda+1}(\Delta_X) = L_{\lambda+2}(\Delta_X^c) = \emptyset$ and $H_{\lambda+1}(\Delta_X^c) = L_{\lambda+2}(\Delta_X) \neq \emptyset$: **$\mathbf{\Sigma}^{-1}_{\lambda+1}$-complete**.
   - **$\mathbf{\Pi}^{-1}_{\lambda+1}$ and all $\mathbf{\Delta}^{-1}_{\lambda+n}, \mathbf{\Sigma}^{-1}_{\lambda+n}, \mathbf{\Pi}^{-1}_{\lambda+n}$ ($n \ge 2$):** apply Functor 3 ($Y \mapsto Y_\lambda$) to the corresponding finite-level witness $Y$ from (3) and (1)!

5. **Top level ($\mathbf{\Pi}^0_2$-complete):** Take $X = (\omega + 1, \text{Scott})$. Since $(\omega, \omega)$ lies above every point of $X^2$, $L_1(\Delta_X) = X^2$. Every point $(a, b) \in X^2$ lies in $\overline{\Delta_X^c}$ (if $a = b < \omega$, $(a, a) \le (a, \omega) \in \Delta_X^c$; if $a = b = \omega$, every basic open $\uparrow n \times \uparrow n$ contains $(n, n+1) \in \Delta_X^c$), so $L_2(\Delta_X) = X^2$. By transfinite induction, $L_\xi(\Delta_X) = X^2 \neq \emptyset$ for all $\xi < \omega_1$, so $L^*(\Delta_X) = X^2 \neq \emptyset$. By Theorem 1(2), $E_\alpha$ is **$\mathbf{\Pi}^0_2$-complete**. $\square$

*(Side check: $\Delta_{(\omega+1, \text{Scott})}$ is also directly $\mathbf{\Pi}^0_2$-complete in $X^2$ via the continuous reduction $g : 2^\omega \to X^2$, $g(x) = (\min(\omega, 2|x|_1), \min(\omega, 2|x|_1 + 1))$, where $|x|_1 = |\{n : x(n) = 1\}|$: $g(x) \in \Delta_X \iff |x|_1 = \omega \iff x \in \mathrm{INF}$, and preimages of basic opens $\uparrow n$ are open.)*

---

## Summary Table of All Wadge Degrees in $\mathbf{\Pi}^0_2(\mathcal{N})$

Write $\xi = \lambda + n$ ($\lambda = 0$ or infinite limit ordinal $< \omega_1$, $n < \omega$):

| Level | Realizable? | Witness $X$ |
|---|---|---|
| $\mathbf{\Sigma}^{-1}_0$ | No (Selivanov) | — |
| $\mathbf{\Pi}^{-1}_0$ | Yes | $P_0$ (singleton) |
| $\mathbf{\Delta}^{-1}_1$ | Yes | $2$ (discrete, $|X| \ge 2$) |
| $\mathbf{\Sigma}^{-1}_1$ | No (Selivanov) | — |
| $\mathbf{\Pi}^{-1}_1$ | Yes | $2^\omega$ (non-discrete Polish) |
| $\mathbf{\Delta}^{-1}_\lambda$ ($\lambda \ge \omega$ lim) | Yes | $\bigsqcup_{n < \omega} P_{\alpha_n}$ ($\alpha_n \uparrow \lambda$) |
| $\mathbf{\Sigma}^{-1}_\lambda$ ($\lambda \ge \omega$ lim) | **No (Theorem 3A)** | — |
| $\mathbf{\Pi}^{-1}_\lambda$ ($\lambda \ge \omega$ lim) | Yes | $P_\lambda$ |
| $\mathbf{\Delta}^{-1}_{\lambda+1}$ ($\lambda \ge \omega$ lim) | Yes | $2_\lambda$ |
| $\mathbf{\Sigma}^{-1}_{\lambda+1}$ ($\lambda \ge \omega$ lim) | Yes | $S_2[P_\lambda]$ |
| $\mathbf{\Pi}^{-1}_{\lambda+2k+1}$ ($k \ge 0$, any $\lambda$; skip $k=0,\lambda=0$) | Yes | $(P_k \times 2^\omega)_\lambda$ |
| $\mathbf{\Delta}^{-1}_{\lambda+2k+2}$ ($k \ge 0$, any $\lambda$) | Yes | $(S_2 \times P_k)_\lambda$ |
| $\mathbf{\Sigma}^{-1}_{\lambda+2k+2}$ ($k \ge 0$, any $\lambda$) | Yes | $(S_2 \times P_k \times 2^\omega)_\lambda$ |
| $\mathbf{\Pi}^{-1}_{\lambda+2k+2}$ ($k \ge 0$, any $\lambda$) | Yes | $P_{\lambda+k+1}$ |
| $\mathbf{\Delta}^{-1}_{\lambda+2k+3}$ ($k \ge 0$, any $\lambda$) | Yes | $(P_{k+1} \sqcup (S_2 \times P_k \times 2^\omega))_\lambda$ |
| $\mathbf{\Sigma}^{-1}_{\lambda+2k+3}$ ($k \ge 0$, any $\lambda$) | Yes | $((S_2 \times P_k)^\top)_\lambda$ |
| $\mathbf{\Pi}^{-1}_2$ ($\lambda=0,k=0$ above) | Yes | $P_1 = \mathbb{S}$ |
| $\mathbf{\Pi}^0_2$-complete | Yes | $(\omega + 1, \text{Scott})$ |

*(Where $Y_0 := Y$ for $\lambda = 0$.)* Every class is characterized exactly by Theorem 1 (via the Hausdorff residue sequence $H_\xi(\Delta_X)$ of the diagonal $\Delta_X \subseteq X \times X$), with explicit separation-axiom characterizations at all levels $\le 2$ (Theorem 2).
