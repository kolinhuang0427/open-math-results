# Disproof of Chen & Yu (2015) Open Question 3: $c(U) \neq c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$

**Target:** `chen-yu-1501.02708-cu-direct-sum`
**Primary source:** Lin Chen and Li Yu, *"Decomposition of bipartite and multipartite unitary gates into the product of controlled unitary gates"*, `arXiv:1501.02708v2 [quant-ph]` (March 18, 2015; *Phys. Rev. A* **91**, 032308, 2015, `DOI:10.1103/PhysRevA.91.032308`), Section VIII (*Conclusions*), Open Question 3 (`decomposition-Chen-Yu-18mar2015_a.tex` lines 1038–1044):

> *"Let $U$ be a bipartite unitary on the $d_A\times d_B$ system. Do the following equations hold?*
> $$c(U) = c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B), \qquad c_s(U) = c_s(U + |d_A+1\rangle\langle d_A+1| \otimes I_B), \qquad c_e(U) = c_e(U + |d_A+1\rangle\langle d_A+1| \otimes I_B).\text{"}$$

## Result

**FALSE (for the first equation $c(U) = c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$ — and also for the sandwich depth $s(U)$).** In fact, the drop upon direct-summing identity blocks on side $A$ is **unbounded**: for every $d \ge 7$, there exists a bipartite unitary $U \in U(d^2)$ on $\mathbb{C}^d \otimes \mathbb{C}^d$ such that $c(U) \ge d - 2$ (in particular $c(U) \ge 6$ at $d = 7$), while padding $A$ by $d(d - 1)$ trivial states gives
$$c\bigl(U \oplus (I_{d(d-1)} \otimes I_d)\bigr) \le 5.$$
Consequently, along the one-state-at-a-time chain $U^{(m)} = U \oplus (I_m \otimes I_d)$ ($m = 0, 1, \dots, d(d-1)$), there exists an integer $m$ (with $U^{(m)}$ acting on $(d + m) \times d$) such that
$$c(U^{(m)}) > c(U^{(m+1)}) = c\bigl(U^{(m)} + |d + m + 1\rangle\langle d + m + 1| \otimes I_d\bigr).$$

*(Note: This improves upon `Example ex:u_6gates` of Chen & Yu, which showed $c(U \otimes I_d) \le 6$ using two $\mathrm{SWAP}_d$ gates — here direct-summing identity blocks needs only **5** controlled unitaries, because the padding subspace $k \neq 0$ only needs to be mapped to itself rather than undergoing $U$.)*

---

## Proof

### Lemma 1 (Universal 5-gate decomposition of $U \oplus (I_{d_A(d_B-1)} \otimes I_B)$)

Let $d_A, d_B \ge 2$ be any integers, and let $U$ be any unitary on $\mathbb{C}^{d_A} \otimes \mathbb{C}^{d_B}$. Let $V = U \oplus (I_{d_A(d_B-1)} \otimes I_B)$ acting on $\mathbb{C}^{d_A d_B} \otimes \mathbb{C}^{d_B}$, where the first $d_A$ basis states of system $A$ carry $U$ and the remaining $d_A(d_B - 1)$ basis states carry $I_B$. Then $V$ is a product of **5** controlled unitaries (alternating $B, A, B, A, B$, all controlled in the computational basis, with no local unitaries or ancillas), so $c(V) \le 5$ (and prepending $I_{A'} \otimes I_B$ gives $s(V) \le 6$).

*Proof.* Label computational basis states modulo $d_A$ or $d_B$ starting from $0$: identify $\mathbb{C}^{d_A d_B} \cong \mathbb{C}^{d_B}_{A_1} \otimes \mathbb{C}^{d_A}_{A_2}$ via $|k, a\rangle_{A_1 A_2} \leftrightarrow |k d_A + a\rangle_A$ for $k \in \mathbb{Z}_{d_B}$ and $a \in \mathbb{Z}_{d_A}$. Then $|0, a\rangle_{A_1 A_2}$ ($a \in \mathbb{Z}_{d_A}$) spans the original $d_A$-dimensional subspace, and $|k, a\rangle_{A_1 A_2}$ ($k \in \{1, \dots, d_B - 1\}, a \in \mathbb{Z}_{d_A}$) spans the $d_A(d_B - 1)$ added states. Thus
$$V = |0\rangle\langle 0|_{A_1} \otimes U_{A_2 B} + \sum_{k=1}^{d_B - 1} |k\rangle\langle k|_{A_1} \otimes I_{A_2 B}.$$

Let $X_{d_B}$ be the cyclic shift unitary on $\mathbb{C}^{d_B}$ defined by $X_{d_B}|j\rangle = |j + 1 \bmod d_B\rangle$. Let $\mathrm{SWAP}_{d_A, d_B} : \mathbb{C}^{d_A} \otimes \mathbb{C}^{d_B} \to \mathbb{C}^{d_B} \otimes \mathbb{C}^{d_A}$ be the unitary isomorphism $|a, b\rangle \mapsto |b, a\rangle$, and set $\widetilde{U} = \mathrm{SWAP}_{d_A, d_B}\, U\, \mathrm{SWAP}_{d_A, d_B}^\dagger \in U(\mathbb{C}^{d_B} \otimes \mathbb{C}^{d_A})$ (so $\widetilde{U}|b, a\rangle = \sum_{a', b'} \langle a', b'|U|a, b\rangle |b', a'\rangle$).

Define five operators on $(A_1 \otimes A_2) \otimes B$ (with all arithmetic on $A_1$ and $B$ indices modulo $d_B$):
1. $G_1 = \sum_{b \in \mathbb{Z}_{d_B}} \bigl(X_{d_B}^{b} \otimes I_{A_2}\bigr) \otimes |b\rangle\langle b|_B$ *(controlled from $B$ in the computational basis: $|k, a, b\rangle \mapsto |k + b, a, b\rangle$)*;
2. $G_2 = \sum_{k \in \mathbb{Z}_{d_B}} \bigl(|k\rangle\langle k|_{A_1} \otimes I_{A_2}\bigr) \otimes X_{d_B}^{-k}$ *(controlled from $A$ in the computational basis: $|k, a, b\rangle \mapsto |k, a, b - k\rangle$)*;
3. $G_3 = \widetilde{U}_{A_1 A_2} \otimes |0\rangle\langle 0|_B + \sum_{b=1}^{d_B - 1} I_{A_1 A_2} \otimes |b\rangle\langle b|_B$ *(controlled from $B$ in the computational basis)*;
4. $G_4 = G_2^\dagger = \sum_{k \in \mathbb{Z}_{d_B}} \bigl(|k\rangle\langle k|_{A_1} \otimes I_{A_2}\bigr) \otimes X_{d_B}^{k}$ *(controlled from $A$ in the computational basis: $|k, a, b\rangle \mapsto |k, a, b + k\rangle$)*;
5. $G_5 = G_1^\dagger = \sum_{b \in \mathbb{Z}_{d_B}} \bigl(X_{d_B}^{-b} \otimes I_{A_2}\bigr) \otimes |b\rangle\langle b|_B$ *(controlled from $B$ in the computational basis: $|k, a, b\rangle \mapsto |k - b, a, b\rangle$)*.

Each $G_i$ is manifestly a valid controlled unitary on $\mathbb{C}^{d_A d_B} \otimes \mathbb{C}^{d_B}$ (since every controlled block $X_{d_B}^{\pm b} \otimes I_{A_2}$, $X_{d_B}^{\pm k}$, $\widetilde{U}_{A_1 A_2}$, and $I_{A_1 A_2}$ is unitary). We verify $G_5 G_4 G_3 G_2 G_1 = V$ on every basis state $|k, a, b\rangle$ ($k, b \in \mathbb{Z}_{d_B}$, $a \in \mathbb{Z}_{d_A}$):
- **Case $k = 0$:**
  $$\begin{aligned}
  |0, a, b\rangle &\xrightarrow{G_1} |b, a, b\rangle \xrightarrow{G_2} |b, a, 0\rangle \xrightarrow{G_3} \sum_{a', b'} \langle a', b'|U|a, b\rangle |b', a', 0\rangle \\
  &\xrightarrow{G_4} \sum_{a', b'} \langle a', b'|U|a, b\rangle |b', a', b'\rangle \xrightarrow{G_5} \sum_{a', b'} \langle a', b'|U|a, b\rangle |0, a', b'\rangle = V|0, a, b\rangle.
  \end{aligned}$$
- **Case $k \in \{1, \dots, d_B - 1\}$:** Since $-k \not\equiv 0 \pmod{d_B}$, $G_3$ acts as the identity on $|k+b, a, -k\rangle$, so
  $$|k, a, b\rangle \xrightarrow{G_1} |k+b, a, b\rangle \xrightarrow{G_2} |k+b, a, -k\rangle \xrightarrow{G_3} |k+b, a, -k\rangle \xrightarrow{G_4} |k+b, a, b\rangle \xrightarrow{G_5} |k, a, b\rangle = V|k, a, b\rangle.$$

By linearity, $G_5 G_4 G_3 G_2 G_1 = V$, so $c(V) \le 5$. Moreover, since $G_1, G_3, G_5$ are controlled from $B$ and $G_2, G_4$ from $A$ in the computational basis, $V = I_{AB}\, G_5\, G_4\, G_3\, G_2\, G_1$ is a $6$-sandwich form, so $s(V) \le 6$. $\square$

### Lemma 2 (Lower bound on $c(U)$ for generic $U \in U(d^2)$)

For any integers $d \ge 2$ and $k \ge 1$, if $k d^3 + 2(k + 1) d^2 < d^4$, then there exists a unitary $U \in U(\mathbb{C}^d \otimes \mathbb{C}^d)$ with $c(U) \ge k + 1$.

*Proof.* By definition (`decomposition-Chen-Yu-18mar2015_a.tex` lines 444–446), every controlled unitary $U_i \in \mathcal{S}$ on $\mathbb{C}^d \otimes \mathbb{C}^d$ has the form $(L_i \otimes M_i) C_i (L_i' \otimes M_i')$ where $L_i, L_i', M_i, M_i' \in U(d)$ and $C_i$ is controlled in the computational basis on either $A$ ($\sum_{j=0}^{d-1} |j\rangle\langle j| \otimes W_{i,j}$ with $W_{i,j} \in U(d)$) or $B$ ($\sum_{j=0}^{d-1} W_{i,j} \otimes |j\rangle\langle j|$ with $W_{i,j} \in U(d)$).

Multiplying $k$ such gates together and merging adjacent local unitaries $(L_i' \otimes M_i')(L_{i+1} \otimes M_{i+1}) = (P_i \otimes Q_i) \in U(d) \times U(d)$ yields, for some pattern $\sigma = (\sigma_1, \dots, \sigma_k) \in \{A, B\}^k$,
$$U_1 \cdots U_k = (P_0 \otimes Q_0)\, C_1\, (P_1 \otimes Q_1)\, C_2 \cdots C_k\, (P_k \otimes Q_k).$$
Thus the set $\{U \in U(d^2) : c(U) \le k\}$ is contained in the finite union $\bigcup_{\sigma \in \{A, B\}^k} \mathrm{im}(\mu_\sigma)$, where each $\mu_\sigma : (U(d) \times U(d))^{k+1} \times (U(d)^d)^k \to U(d^2)$ is a smooth map between smooth real manifolds. Since $\dim_{\mathbb{R}} U(m) = m^2$, the domain has real dimension
$$2(k + 1) d^2 + k \cdot d \cdot d^2 = k d^3 + 2(k + 1) d^2 < d^4 = \dim_{\mathbb{R}} U(d^2).$$
By Sard's theorem, each $\mathrm{im}(\mu_\sigma)$ has Haar measure zero in $U(d^2)$; since there are only $2^k$ patterns $\sigma$, their union also has Haar measure zero in $U(d^2)$. Hence there exists $U \in U(d^2)$ with $c(U) \ge k + 1$. $\square$

### Deduction of the Disproof

Take $d = 7$ and $k = 5$. Then
$$k d^3 + 2(k + 1) d^2 = 5 \cdot 343 + 12 \cdot 49 = 1715 + 588 = 2303 < 2401 = 7^4.$$
By Lemma 2, there exists a $7 \times 7$ unitary $U \in U(49)$ with $c(U) \ge 6$. (And in general, for any $d \ge 7$, taking $k = d - 3$ gives $(d-3)d^3 + 2(d-2)d^2 = d^4 - d^3 - 4d^2 < d^4$, so $c(U) \ge d - 2$!)

Define $U^{(m)} = U \oplus (I_m \otimes I_7)$ on $(7 + m) \times 7$ for $m = 0, 1, \dots, 42$, where $U^{(m+1)} = U^{(m)} + |7 + m + 1\rangle\langle 7 + m + 1| \otimes I_7$ (in $1$-indexed notation matching the paper). We have:
- $c(U^{(0)}) = c(U) \ge 6$;
- $c(U^{(42)}) \le 5$ by Lemma 1 (since $7 \cdot (7 - 1) = 42$).

Therefore, setting
$$m := \max\bigl\{j \in \{0, 1, \dots, 41\} : c(U^{(j)}) \ge 6\bigr\}$$
(which is well-defined because $c(U^{(0)}) \ge 6$ and $c(U^{(42)}) \le 5$), we immediately obtain $c(U^{(m)}) \ge 6$ and $c(U^{(m+1)}) \le 5$, hence
$$c(U^{(m)}) > c(U^{(m+1)}) = c\bigl(U^{(m)} + |7 + m + 1\rangle\langle 7 + m + 1| \otimes I_7\bigr)$$
without assuming monotonicity of $j \mapsto c(U^{(j)})$. This disproves the first equation in Open Question 3 (`eq:questions1`). (Similarly, since $s(U) \ge c(U)$ and $s(U^{(42)}) \le 6$ by Lemma 1, taking $d = 7$ with $k = 6$ for $s$ — where $6 d^3 = 2058 < 2401 = d^4$, since sandwich forms have no local unitaries — gives $s(U^{(0)}) \ge 7 > 6 \ge s(U^{(42)})$, so $m_s := \max\{j \in \{0, \dots, 41\} : s(U^{(j)}) \ge 7\}$ satisfies $s(U^{(m_s)}) > s(U^{(m_s+1)})$, refuting $s(U) = s(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ as well.) $\square$

---

## What Is Not Established

- We do **not** settle the second and third equations of Open Question 3 (`eq:questions1`), namely whether $c_s(U) = c_s(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ and $c_e(U) = c_e(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ always hold.
- Our counterexample $U$ is existential (measure-theoretic via Sard's theorem, not an explicit unitary matrix) and identifies a step $m \in \{0, \dots, 41\}$ without pinning down the exact value of $m$ (in particular, we do not check whether $m = 0$ already drops $c$).
- Not yet Lean-checked (the algebraic 5-gate identity and all dimension inequalities are verified exactly by `verify.py`).
