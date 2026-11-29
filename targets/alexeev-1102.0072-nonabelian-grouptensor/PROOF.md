# Proof: Upper Bounds on the Tensor Rank of Non-Abelian Group Tensors $T_G^d$ Over Small Fields

**Target:** `targets/alexeev-1102.0072-nonabelian-grouptensor/`  
**Label:** Written proof, internally verified on exact finite-field / symbolic test suites (`verify.py`); not peer-reviewed.

---

## 1. Exact Primary-Source Statement & Definitions

**Primary Source:** Boris Alexeev, Michael A. Forbes, and Jacob Tsimerman, *"Tensor Rank: Some Lower and Upper Bounds"*, `arXiv:1102.0072v1` (2011-02-01, 27 pages; sole arXiv version; conference abstract in *IEEE CCC 2011*, pp. 283–291, DOI `10.1109/CCC.2011.28`). Section 6 / Subsection 6.2 of `arXiv:1102.0072v1` corresponds to Section 4 / Subsection 4.2 of the CCC 2011 proceedings version.

### Verbatim Quotes from `arXiv:1102.0072v1`

**Definition of Group Tensors** (§6.2, `tensor-rank.arXiv.tex`, lines 634–639):
> Let $G$ be a finite group (written multiplicatively, with identity $1_G$), and $\mathbb{F}$ a field. Define the order-$d$ **group tensor** $T_G^d : G^d \to \mathbb{F}$ by
> $$T_G^d(g_1, \ldots, g_d) = \llbracket g_1 \cdots g_d = 1_G \rrbracket.$$

**Definition of Tensor Rank** (§4, lines 331–354):
> A tensor $T : \prod_{j=1}^d [n_j] \to \mathbb{F}$ is **simple** if for $j \in [d]$ there are vectors $\vec{v}_j \in \mathbb{F}^{n_j}$ such that $T = \bigotimes_{j=1}^d \vec{v}_j$, i.e., $T(i_1, \dots, i_d) = \prod_{j=1}^d \vec{v}_j(i_j)$. The **rank** of $T$ is
> $$\operatorname{rank}_{\mathbb{F}}(T) = \min\left\{ r : T = \sum_{k=1}^r \bigotimes_{j=1}^d \vec{v}_{j,k}, \;\; \vec{v}_{j,k} \in \mathbb{F}^{n_j} \right\}.$$

**Open Question** (§6.2 / CCC §4.2, lines 878–883, following Corollary `cor:interpolate-abel-group-any-field`):
> This last result shows that for any finite abelian group, any field and any large $d$, the rank of the corresponding group tensor is far from possible $\Omega(n^{d-1})$. These results do not settle the rank of group tensors for non-abelian groups over small fields, and leaves the open question whether the methods of Theorem~\ref{thm:repthyrank} or Proposition~\ref{prop:interpolate} (or other methods) can resolve this case.

**Parallel Summary in §3 ("Our Results")** (lines 263–269):
> In each case, we show that group tensors have rank far from the maximal $\Theta_d(|G|^{d-1})$, and thus are not good candidates for high tensor rank for large $d$ (which are needed for Raz's application). We are unable to place non-trivial upper bounds on the rank of $T_G^d$ for $G$ non-abelian and small $\mathbb{F}$, but it seems natural to conjecture that strong upper-bounds exist given the above results.

---

## 2. Main Results & Scope Summary

We resolve the open question of Alexeev–Forbes–Tsimerman (`arXiv:1102.0072v1` §6.2 / CCC §4.2) at four progressively stronger levels:

1. **Theorem 1 (Universal Non-Trivial Upper Bound — ALL Finite Groups, ALL Fields, ALL $d \ge 3$, Completely Self-Contained & CFSG-Free):**  
   For **every** finite group $G$ of order $n = |G| \ge 2$, **every** field $\mathbb{F}$, and **every** $d \ge 3$, letting $A \le G$ be a maximum-order abelian subgroup of $G$:
   $$\operatorname{rank}_{\mathbb{F}}(T_G^3) \le \frac{n^2}{|A|^{1/4}}, \qquad \operatorname{rank}_{\mathbb{F}}(T_G^d) \le \min\!\left(\frac{n^{d-1}}{|A|^{1/4}},\;\; |A|^{1/8} \left(\frac{n}{|A|^{1/8}}\right)^d\right).$$
   In particular:
   - *(Universal $o(n^{d-1})$ bound, elementary & CFSG-free):* For all $n \ge 16$, every field $\mathbb{F}$, and all $d \ge 3$,
     $$\operatorname{rank}_{\mathbb{F}}(T_G^d) \le n^{d-1} \cdot \left(\frac{2(\log_2 \log_2 n)^2}{\log_2 n}\right)^{1/4} = o(n^{d-1})$$
     (and $\le n^{d-1} \cdot 2^{-\Omega(\sqrt{\log_2 n})}$ via Pyber's theorem $|A| \ge 2^{c\sqrt{\log_2 n}}$).
   - *(Exponentially small in $d$ for every fixed group $G$):* For every fixed nontrivial finite group $G$ ($|A| \ge 2$) and every field $\mathbb{F}$,
     $$\operatorname{rank}_{\mathbb{F}}(T_G^d) \le 2^{1/8} \left(2^{-1/8} n\right)^d \qquad (\forall d \ge 3, \; 2^{-1/8} < 0.918),$$
     with **no** $\log d$ factor.

2. **Theorem 2 (Coprime Small-Field Bound Matching `thm:repthyrank`'s $|G|^{d/2}$ Exponent):**  
   For **every** finite field $\mathbb{F}_q$, **every** finite group $G$ with $\operatorname{char}(\mathbb{F}_q) \nmid |G|$ (removing the roots-of-unity requirement of `thm:repthyrank` completely; in particular covering **all** odd-order non-abelian groups over $\mathbb{F}_2$), and **every** $d \ge 2$:
   $$\operatorname{rank}_{\mathbb{F}_q}(T_G^d) \le d \cdot \max\!\Big(1, \big\lceil \log_q(d(|G|-1)+1) \big\rceil\Big)^{d-1} \cdot |G|^{d/2}.$$

3. **Theorem 3 (Modular Symmetric & Alternating Groups Over EVERY Field via Iwahori–Hecke Deformation + Interpolation):**  
   Synthesizing *both* representation theory (`thm:repthyrank`) and polynomial interpolation (`prop:interpolate`) via a completely self-contained deformation through the Iwahori–Hecke algebra $\mathcal{H}_q(S_n)$: for **every** $n \ge 2$, **every** finite field $\mathbb{F}_q$ (including $\mathbb{F}_2$!), and **every** $d \ge 2$, setting $D = (d-1)\binom{n}{2}$ and $r = \max\big(1, \lceil \log_q(D + 2n^2) \rceil\big)$,
   $$\operatorname{rank}_{\mathbb{F}_q}(T_{S_n}^d) \le r^{d-1} \left((d-1)\binom{n}{2} + 1\right) \sum_{\lambda \vdash n} (f^\lambda)^d \le r^{d-1} \left((d-1)\binom{n}{2} + 1\right) (n!)^{d/2},$$
   and over every infinite field $\mathbb{F}$ the same holds with $r = 1$. In particular, for the alternating group $A_n \le S_n$,
   $$\operatorname{rank}_{\mathbb{F}_q}(T_{A_n}^d) \le r^{d-1} \left((d-1)\binom{n}{2} + 1\right) 2^{d/2} |A_n|^{d/2}.$$
   In Raz's regime $\omega(1) \le d \le O(\log(n!)/\log\log(n!)) = O(n)$, this yields $\operatorname{rank}_{\mathbb{F}_q}(T_{S_n}^d) \le (n!)^{d/2 + o(d)}$, matching AFT11's characteristic-$0$ bound `thm:repthyrank` for the flagship non-abelian family $S_n$ even in characteristic $2$.

4. **Theorem 4 (Uniform Constant-Exponent Bounds $|G|^{(1-\varepsilon)d}$ for All Finite Simple Groups and All 2-Step Nilpotent Elementary-$2$ Groups):**
   - *(All finite simple groups, ruling out Raz's threshold over every field):* Combining Theorem 3 ($A_n$, $n \ge 23$), explicit disjoint $3$-cycles ($A_6..A_{22}$) and $V_4 \le A_5$, explicit abelian unipotent subgroups of finite simple groups of Lie type ($|A| \ge |S|^{1/26}$ via elementary matrix blocks / root systems / $Z(U)$), cyclic groups, and Lemma 1.4's Sylow–Miller bound on all 26 sporadic simple groups, **every** finite simple group $S$ and **every** field $\mathbb{F}$ satisfies $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^{207/104}$ and $\operatorname{rank}_{\mathbb{F}}(T_S^d) \le |S|^{(1 - 1/250) d}$ for all $d \ge 6$.
   - *(All 2-step nilpotent $2$-groups $1 \to \mathbb{F}_2^r \to P \to \mathbb{F}_2^k \to 1$, including Ol'shanskii groups with maximal abelian subgroup of order only $2^{O(\sqrt{k})}$):* Balancing coset reduction on $Z(P)$ against the multilinear degree-$r$ matrix rank of the bilinear 2-cocycle gives $\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le O(k^3 r^3) |P|^{11/6}$ and $\operatorname{rank}_{\mathbb{F}_2}(T_P^d) \le O(k^3 r^3)^{d/2} |P|^{(11/12) d}$ for all even $d$.

### Explicit Statement of What Is Not Established

While Theorem 1 establishes a universal non-trivial upper bound $\operatorname{rank}_{\mathbb{F}}(T_G^d) = o(|G|^{d-1})$ for **all** finite groups $G$, **all** fields $\mathbb{F}$, and **all** $d \ge 3$ (and exponential decay $(2^{-1/8}|G|)^d$ for every fixed $G$ as $d \to \infty$), and Theorems 2–4 establish strong polynomial-exponent savings $|G|^{d/2+o(d)}$ or $|G|^{(1-\varepsilon)d}$ for all coprime groups, all $S_n$ and $A_n$, all finite simple groups, and all 2-step nilpotent $2$-groups over every field, it **remains open** whether a uniform constant-exponent saving $\operatorname{rank}_{\mathbb{F}_p}(T_P^d) \le |P|^{(1-\varepsilon)d}$ (simultaneously as $|P|, d \to \infty$, as required to refute Raz's $|P|^{(1-o(1))d}$ hypothesis for every group sequence) holds for arbitrary wild unbounded-nilpotency-class $p$-groups $P$ whose largest abelian subgroup has order $|P|^{o(1)}$.

---

## 3. Preliminaries & Field-Transfer Lemma

For completeness, we recall two basic properties of tensor rank over an arbitrary field $\mathbb{F}$.

**Lemma 0.1 (Restriction & Direct Product Submultiplicativity).**
1. If $H \le G$ is a subgroup, then $T_H^d$ is the restriction of $T_G^d$ to $H^d$, so $\operatorname{rank}_{\mathbb{F}}(T_H^d) \le \operatorname{rank}_{\mathbb{F}}(T_G^d)$.
2. For any finite groups $G_1, G_2$, $T_{G_1 \times G_2}^d((g_1, h_1), \dots, (g_d, h_d)) = T_{G_1}^d(g_1, \dots, g_d) \cdot T_{G_2}^d(h_1, \dots, h_d)$, so $\operatorname{rank}_{\mathbb{F}}(T_{G_1 \times G_2}^d) \le \operatorname{rank}_{\mathbb{F}}(T_{G_1}^d) \cdot \operatorname{rank}_{\mathbb{F}}(T_{G_2}^d)$.

*Proof.* (1) Restrict each factor vector $\vec{v}_{j,k} \in \mathbb{F}^G$ in a rank-$R$ decomposition of $T_G^d$ to $H$. (2) Multiply the decompositions term-by-term (this is Lemma `lem:tensoring-rank` of `arXiv:1102.0072v1`). $\square$

**Lemma 0.2 (Field Transfer — `lem:changefields` of `arXiv:1102.0072v1`).**
Let $\mathbb{K}/\mathbb{F}$ be a finite field extension of degree $m = [\mathbb{K} : \mathbb{F}]$. For any tensor $T : \prod_{j=1}^d S_j \to \mathbb{F}$,
$$\operatorname{rank}_{\mathbb{F}}(T) \le m^{d-1} \cdot \operatorname{rank}_{\mathbb{K}}(T).$$

*Proof.* Choose an $\mathbb{F}$-basis $b_1, \dots, b_m$ of $\mathbb{K}$ with $b_1 = 1$, and let $\pi : \mathbb{K} \to \mathbb{F}$ be the $\mathbb{F}$-linear projection onto the $b_1$-coordinate, so $\pi(x) = x$ for all $x \in \mathbb{F}$. Representing left multiplication by $x \in \mathbb{K}$ in this basis gives an injective $\mathbb{F}$-algebra homomorphism $\mu : \mathbb{K} \to M_m(\mathbb{F})$ whose first column is the coordinate vector of $x \cdot b_1 = x$; hence $\mu(x)_{1,1} = \pi(x)$ for all $x \in \mathbb{K}$. Given $T = \sum_{\ell=1}^R \bigotimes_{j=1}^d \vec{a}_{j,\ell}$ over $\mathbb{K}$, since $T$ takes values in $\mathbb{F}$,
$$T(i_1, \dots, i_d) = \pi\big(T(i_1, \dots, i_d)\big) = \sum_{\ell=1}^R \pi\!\left(\prod_{j=1}^d \vec{a}_{j,\ell}(i_j)\right) = \sum_{\ell=1}^R \left(\mu(\vec{a}_{1,\ell}(i_1)) \cdots \mu(\vec{a}_{d,\ell}(i_d))\right)_{1,1}.$$
Expanding the $(1,1)$-entry of the product of $d$ matrices of size $m \times m$ produces $m^{d-1}$ simple $\mathbb{F}$-tensors per $\ell$:
$$\left(\mu(\vec{a}_{1,\ell}(i_1)) \cdots \mu(\vec{a}_{d,\ell}(i_d))\right)_{1,1} = \sum_{k_1, \dots, k_{d-1} = 1}^m \mu(\vec{a}_{1,\ell}(i_1))_{1, k_1} \mu(\vec{a}_{2,\ell}(i_2))_{k_1, k_2} \cdots \mu(\vec{a}_{d,\ell}(i_d))_{k_{d-1}, 1}.$$
Summing over $\ell \in [R]$ gives $\operatorname{rank}_{\mathbb{F}}(T) \le m^{d-1} R$. $\square$

---

## 4. Proof of Theorem 1 (Universal Non-Trivial Upper Bound for All Finite Groups & All Fields)

We build Theorem 1 from four completely self-contained lemmas.

### Lemma 1.1 (Field-Independent Abelian Bound $\operatorname{rank}_{\mathbb{F}}(T_A^3) \le |A|^{7/4}$)

Let $A$ be any finite abelian group and $\mathbb{F}$ any field. Then
$$\operatorname{rank}_{\mathbb{F}}(T_A^3) \le |A|^{7/4}.$$

*Proof.* By the Structure Theorem for Finite Abelian Groups, $A \cong \prod_{i=1}^t \mathbb{Z}_{n_i}$ for integers $n_i \ge 2$ with $\prod_{i=1}^t n_i = |A|$. By Lemma 0.1(2), it suffices to show $\operatorname{rank}_{\mathbb{F}}(T_{\mathbb{Z}_n}^3) \le n^{7/4}$ for every integer $n \ge 1$ and every field $\mathbb{F}$.

For any integer $n \ge 1$, let $M(n)$ denote the minimum number of bilinear multiplications over $\mathbb{Z}$ needed to compute the polynomial product $f(x)g(x) = \sum_{k=0}^{2n-2} c_k x^k$ of two polynomials $f(x) = \sum_{i=0}^{n-1} a_i x^i$ and $g(x) = \sum_{j=0}^{n-1} b_j x^j$. Because reducing $f(x)g(x)$ modulo $x^n - 1$ is a $\mathbb{Z}$-linear map on the coefficients $(c_0, \dots, c_{2n-2})$ and $T_{\mathbb{Z}_n}^3(i, j, k) = \llbracket i + j + k \equiv 0 \pmod n \rrbracket$ is obtained from multiplication in $\mathbb{F}[\mathbb{Z}_n] = \mathbb{F}[x]/(x^n - 1)$ by permuting the third mode ($k \mapsto -k \bmod n$), we have
$$\operatorname{rank}_{\mathbb{F}}(T_{\mathbb{Z}_n}^3) \le M(n) \qquad \text{over EVERY field } \mathbb{F}.$$

We bound $M(n)$ over $\mathbb{Z}$:
- $M(1) = 1 \le 1^{7/4}$.
- $M(2) \le 3 < 2^{7/4}$ ($3^4 = 81 < 128 = 2^7$), via $m_0 = a_0 b_0$, $m_1 = a_1 b_1$, $m_{01} = (a_0+a_1)(b_0+b_1)$, giving $c_0 = m_0$, $c_1 = m_{01} - m_0 - m_1$, $c_2 = m_1$.
- $M(3) \le 6 < 3^{7/4}$ ($6^4 = 1296 < 2187 = 3^7$), via the exact 6-multiplication $\mathbb{Z}$-identity:
  $$m_0 = a_0 b_0, \quad m_1 = a_1 b_1, \quad m_2 = a_2 b_2, \quad m_{01} = (a_0+a_1)(b_0+b_1), \quad m_{02} = (a_0+a_2)(b_0+b_2), \quad m_{12} = (a_1+a_2)(b_1+b_2),$$
  which recovers all five product coefficients over $\mathbb{Z}$:
  $$c_0 = m_0, \quad c_1 = m_{01} - m_0 - m_1, \quad c_2 = m_{02} - m_0 - m_2 + m_1, \quad c_3 = m_{12} - m_1 - m_2, \quad c_4 = m_2.$$
- For every $n \ge 4$, let $b = \lceil n/2 \rceil$ and $a = \lfloor n/2 \rfloor = n - b$. Writing $f(x) = f_0(x) + x^b f_1(x)$ and $g(x) = g_0(x) + x^b g_1(x)$ with $\deg f_0, \deg g_0 < b$ and $\deg f_1, \deg g_1 < a \le b$, Karatsuba's identity
  $$f(x) g(x) = f_0(x) g_0(x) + x^b\big((f_0 + f_1)(g_0 + g_1) - f_0 g_0 - f_1 g_1\big) + x^{2b} f_1(x) g_1(x)$$
  holds over $\mathbb{Z}$ and yields the recurrence
  $$M(n) \le 2 M(\lceil n/2 \rceil) + M(\lfloor n/2 \rfloor).$$

We prove $M(n) \le n^{7/4}$ for all $n \ge 1$ by strong induction on $n$:
- Base cases $n \in \{1, 2, 3, 4, 5, 6\}$:
  - $n = 1, 2, 3$: checked above.
  - $n = 4$: $M(4) \le 3 M(2) \le 9$; $9^4 = 6561 < 16384 = 4^7$.
  - $n = 5$: $M(5) \le 2 M(3) + M(2) \le 15$; $15^4 = 50625 < 78125 = 5^7$.
  - $n = 6$: $M(6) \le 3 M(3) \le 18$; $18^4 = 104976 < 279936 = 6^7$.
- Inductive step for even $n = 2k \ge 8$:
  $$M(2k) \le 3 M(k) \le 3 k^{7/4} = \frac{3}{2^{7/4}} (2k)^{7/4} < (2k)^{7/4},$$
  since $3^4 = 81 < 128 = 2^7$.
- Inductive step for odd $n = 2k + 1 \ge 7$ (so $x := 1/n \in (0, 1/7]$):
  $$M(n) \le 2 M\left(\frac{n+1}{2}\right) + M\left(\frac{n-1}{2}\right) \le \frac{2(1+x)^{7/4} + (1-x)^{7/4}}{2^{7/4}} \cdot n^{7/4}.$$
  We bound the numerator on $x \in [0, 1/7]$:
  1. For $h_1(x) := (1+x)^{7/4} - \left(1 + \frac{7}{4} x + \frac{21}{32} x^2\right)$, we have $h_1(0) = h_1'(0) = h_1''(0) = 0$ and $h_1'''(x) = -\frac{21}{64}(1+x)^{-5/4} < 0$ for $x \ge 0$, so $(1+x)^{7/4} \le 1 + \frac{7}{4} x + \frac{21}{32} x^2$.
  2. For $h_2(x) := (1-x)^{7/4} - \left(1 - \frac{7}{4} x + x^2\right)$, we have $h_2(0) = h_2'(0) = 0$ and $h_2''(x) = \frac{21}{16}(1-x)^{-1/4} - 2$. For $x \in [0, 1/7]$, $(1-x)^{-1/4} \le (7/6)^{1/4}$, and $\frac{21}{16}(7/6)^{1/4} < 2$ because $21^4 \cdot 7 = 1{,}361{,}367 < 6{,}291{,}456 = 32^4 \cdot 6$. Hence $h_2''(x) < 0$ on $[0, 1/7]$, giving $(1-x)^{7/4} \le 1 - \frac{7}{4} x + x^2$.

  Combining (1) and (2) for $x \in (0, 1/7]$:
  $$2(1+x)^{7/4} + (1-x)^{7/4} \le 3 + \frac{7}{4} x + \frac{37}{16} x^2 \le 3 + \frac{1}{4} + \frac{37}{784} = \frac{2585}{784} < 2^{7/4},$$
  where the strict inequality holds in exact integer arithmetic since $2585^4 = 44{,}652{,}272{,}005{,}625 < 48{,}367{,}532{,}457{,}984 = 128 \cdot 784^4$. Thus $M(n) \le n^{7/4}$ for all $n \ge 1$. $\square$

### Lemma 1.2 (Non-Normal Subgroup Coset Reduction)

Let $G$ be any finite group, $H \le G$ any subgroup (**not necessarily normal**), and $\mathbb{F}$ any field. Then
$$\operatorname{rank}_{\mathbb{F}}(T_G^3) \le [G : H]^2 \cdot \operatorname{rank}_{\mathbb{F}}(T_H^3).$$

*Proof.* Choose a complete set of left coset representatives $R_L \subseteq G$ so that $G = \bigsqcup_{r \in R_L} rH$, and a complete set of right coset representatives $R_R \subseteq G$ so that $G = \bigsqcup_{s \in R_R} Hs$, with $|R_L| = |R_R| = [G : H]$.

For any $(g_1, g_2, g_3) \in G^3$, there exist unique $r \in R_L, a \in H$ with $g_1 = ra$, and unique $s \in R_R, b \in H$ with $g_2 = bs$. Then
$$g_1 g_2 g_3 = 1_G \iff r a b s g_3 = 1_G \iff a b (s g_3 r) = 1_G.$$
Since $a, b \in H$, the equality $ab(sg_3 r) = 1_G$ forces $sg_3 r = (ab)^{-1} \in H$, i.e., $g_3 \in s^{-1} H r^{-1}$. Because each $g_1$ belongs to a unique left coset $rH$ and each $g_2$ belongs to a unique right coset $Hs$, we have the exact identity of functions $G^3 \to \mathbb{F}$:
$$T_G^3(g_1, g_2, g_3) = \sum_{r \in R_L} \sum_{s \in R_R} \llbracket g_1 \in rH \rrbracket \cdot \llbracket g_2 \in Hs \rrbracket \cdot \llbracket g_3 \in s^{-1}Hr^{-1} \rrbracket \cdot T_H^3(r^{-1} g_1,\; g_2 s^{-1},\; s g_3 r).$$
Let $R = \operatorname{rank}_{\mathbb{F}}(T_H^3)$ and write $T_H^3(a, b, c) = \sum_{\ell=1}^R u_\ell(a) v_\ell(b) w_\ell(c)$ with $u_\ell, v_\ell, w_\ell : H \to \mathbb{F}$. For each $(r, s) \in R_L \times R_R$ and $\ell \in [R]$, define $\tilde{u}_{r,\ell}, \tilde{v}_{s,\ell}, \tilde{w}_{r,s,\ell} : G \to \mathbb{F}$ by
$$\tilde{u}_{r,\ell}(g_1) = \begin{cases} u_\ell(r^{-1}g_1) & g_1 \in rH, \\ 0 & \text{else}, \end{cases} \quad
\tilde{v}_{s,\ell}(g_2) = \begin{cases} v_\ell(g_2 s^{-1}) & g_2 \in Hs, \\ 0 & \text{else}, \end{cases} \quad
\tilde{w}_{r,s,\ell}(g_3) = \begin{cases} w_\ell(s g_3 r) & g_3 \in s^{-1}Hr^{-1}, \\ 0 & \text{else}. \end{cases}$$
Then
$$T_G^3 = \sum_{r \in R_L} \sum_{s \in R_R} \sum_{\ell=1}^R \tilde{u}_{r,\ell} \otimes \tilde{v}_{s,\ell} \otimes \tilde{w}_{r,s,\ell},$$
exhibiting a decomposition of $T_G^3$ into $|R_L| \cdot |R_R| \cdot R = [G : H]^2 \operatorname{rank}_{\mathbb{F}}(T_H^3)$ simple tensors over $\mathbb{F}$. $\square$

### Lemma 1.3 (Layer Extension & Pairwise Contraction for General Order $d \ge 3$)

Let $G$ be any finite group, $\mathbb{F}$ any field, and $d \ge 3$. Setting $R_3 := \operatorname{rank}_{\mathbb{F}}(T_G^3)$, we have:
1. *(Layer extension)* $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le |G|^{d-3} R_3$.
2. *(Pairwise contraction)* For every integer $m \ge 1$, $\operatorname{rank}_{\mathbb{F}}(T_G^{2m}) \le R_3^m$; consequently, for every $d \ge 3$,
   $$\operatorname{rank}_{\mathbb{F}}(T_G^d) \le |G|^{d \bmod 2} \cdot R_3^{\lfloor d/2 \rfloor}.$$

*Proof.*
(1) Write
$$T_G^d(g_1, \dots, g_d) = \sum_{h_4, \dots, h_d \in G} T_G^3(g_1, g_2, g_3 h_4 \cdots h_d) \prod_{j=4}^d \llbracket g_j = h_j \rrbracket.$$
For each fixed tuple $(h_4, \dots, h_d) \in G^{d-3}$, right multiplication $g_3 \mapsto g_3 (h_4 \cdots h_d)$ is a bijection of $G$, so $(g_1, g_2, g_3) \mapsto T_G^3(g_1, g_2, g_3 h_4 \cdots h_d)$ has rank $R_3$. Tensoring with the rank-1 indicator $\bigotimes_{j=4}^d \delta_{h_j}$ and summing over $|G|^{d-3}$ tuples yields $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le |G|^{d-3} R_3$.

(2) Let $T_G^3(x, y, z) = \sum_{\alpha=1}^{R_3} u_\alpha(x) v_\alpha(y) w_\alpha(z)$. For any $(g_1, \dots, g_{2m}) \in G^{2m}$, we have $g_1 g_2 \cdots g_{2m} = 1_G$ if and only if the unique tuple $(z_1, \dots, z_m) \in G^m$ satisfying $g_{2k-1} g_{2k} z_k = 1_G$ for all $k \in [m]$ (namely $z_k = (g_{2k-1} g_{2k})^{-1}$) obeys $z_1^{-1} z_2^{-1} \cdots z_m^{-1} = 1_G$. Because at most one tuple $(z_1, \dots, z_m)$ makes $\prod_{k=1}^m T_G^3(g_{2k-1}, g_{2k}, z_k)$ nonzero, the following identity holds identically over every field $\mathbb{F}$ (with no characteristic dependence):
$$T_G^{2m}(g_1, \dots, g_{2m}) = \sum_{z_1, \dots, z_m \in G} T_G^m(z_1^{-1}, \dots, z_m^{-1}) \prod_{k=1}^m T_G^3(g_{2k-1}, g_{2k}, z_k).$$
Substituting the rank-$R_3$ decomposition of each factor $T_G^3(g_{2k-1}, g_{2k}, z_k)$ and interchanging the finite sums gives
$$T_G^{2m}(g_1, \dots, g_{2m}) = \sum_{\alpha_1, \dots, \alpha_m = 1}^{R_3} c_{\alpha_1, \dots, \alpha_m} \prod_{k=1}^m \big(u_{\alpha_k}(g_{2k-1}) v_{\alpha_k}(g_{2k})\big),$$
where $c_{\alpha_1, \dots, \alpha_m} := \sum_{z_1, \dots, z_m \in G} T_G^m(z_1^{-1}, \dots, z_m^{-1}) \prod_{k=1}^m w_{\alpha_k}(z_k) \in \mathbb{F}$. Absorbing $c_{\alpha_1, \dots, \alpha_m}$ into the first mode expresses $T_G^{2m}$ as a sum of $R_3^m$ simple tensors, proving $\operatorname{rank}_{\mathbb{F}}(T_G^{2m}) \le R_3^m$.

For odd $d = 2m + 1$, fixing $g_{2m+1} = h \in G$ gives $T_G^{2m+1}(g_1, \dots, g_{2m}, h) = T_G^{2m}(g_1, \dots, g_{2m-1}, g_{2m} h)$, which has rank $\le R_3^m$; summing over the $|G|$ choices of $h$ gives $\operatorname{rank}_{\mathbb{F}}(T_G^{2m+1}) \le |G| R_3^m$. $\square$

### Lemma 1.4 (Elementary Self-Contained Abelian Subgroup Bound)

Every finite group $G$ of order $n \ge 2$ contains an abelian subgroup $A \le G$ with $|A| \ge 2$. Moreover, for all $n \ge 16$, $G$ contains an abelian subgroup $A \le G$ satisfying
$$|A| \ge \frac{\log_2 n}{2(\log_2 \log_2 n)^2}.$$

*Proof.* For $n \ge 2$, any non-identity element generates a cyclic (abelian) subgroup of order $\ge 2$. Now suppose $n \ge 16$, so $\log_2 n \ge 4$ and $\log_2 \log_2 n \ge 2$, and set
$$T := \frac{\log_2 n}{2(\log_2 \log_2 n)^2} > 0.$$
Write the prime factorization $n = \prod_{j=1}^s p_j^{e_j}$ ($p_1 < \dots < p_s$ primes, $e_j \ge 1$).
- **Case 1:** Some prime divisor $p_j$ satisfies $p_j \ge T$. By Cauchy's theorem, $G$ contains an element of order $p_j$, generating a cyclic (abelian) subgroup $A$ of order $p_j \ge T$.
- **Case 2:** Every prime divisor $p_j$ satisfies $p_j < T$. Since all primes are positive integers, $s < T$. Hence $\max_j p_j^{e_j} \ge n^{1/s} > n^{1/T} = 2^{2(\log_2 \log_2 n)^2}$. Pick a prime power $p^e \mid n$ with $p^e > 2^{2(\log_2 \log_2 n)^2}$, so $e \log_2 p > 2(\log_2 \log_2 n)^2$. By Sylow's theorem, $G$ has a Sylow $p$-subgroup $P$ of order $p^e$.

  Let $A \trianglelefteq P$ be an abelian normal subgroup of $P$ of maximal order, with $|A| = p^a$ ($a \ge 1$ since $Z(P) \neq 1$). We claim $C_P(A) = A$. Otherwise $C_P(A)/A$ is a nontrivial normal subgroup of the finite $p$-group $P/A$, so $(C_P(A)/A) \cap Z(P/A) \neq \{1\}$ (every nontrivial normal subgroup of a finite $p$-group intersects its center nontrivially, by the class equation). Choosing $x \in C_P(A) \setminus A$ whose coset $xA$ lies in $Z(P/A)$, the subgroup $\langle A, x \rangle$ is abelian (since $x \in C_P(A)$), normal in $P$ (since $xA \in Z(P/A)$ implies $[x, P] \subseteq A \subseteq \langle A, x \rangle$), and strictly larger than $A$, contradicting maximality.

  Because $C_P(A) = A$, conjugation embeds $P/A$ injectively into $\operatorname{Aut}(A)$. Every finite group of order $p^a$ has a generating set of size at most $a$ (each newly added generator at least doubles — indeed multiplies by $\ge p$ — the generated subgroup order), and an automorphism is uniquely determined by the images of these $\le a$ generators in $A$. Thus $|P/A| \le |\operatorname{Aut}(A)| \le (p^a)^a = p^{a^2}$, whence
  $$p^e = |P| = |A| \cdot |P/A| \le p^{a + a^2} \le p^{2a^2} \implies a \ge \sqrt{e/2}.$$
  Since $p \ge 2 \implies \log_2 p \ge 1$, we obtain
  $$\log_2 |A| = a \log_2 p \ge \sqrt{\frac{e}{2}} \log_2 p \ge \sqrt{\frac{e \log_2 p}{2}} > \sqrt{\frac{2(\log_2 \log_2 n)^2}{2}} = \log_2 \log_2 n,$$
  so $|A| > \log_2 n \ge T$. $\square$

*(Remark: Pyber (1997, *Bull. London Math. Soc.* 29, using CFSG) strengthened the abelian subgroup lower bound to $|A| \ge 2^{c\sqrt{\log_2 n}}$ for an absolute constant $c > 0$.)*

### Proof of Theorem 1

Let $G$ be any finite group of order $n \ge 2$, $\mathbb{F}$ any field, and $A \le G$ a maximum-order abelian subgroup. Combining Lemma 1.2 (with $H = A$) and Lemma 1.1 yields
$$R_3 := \operatorname{rank}_{\mathbb{F}}(T_G^3) \le \left(\frac{n}{|A|}\right)^2 \operatorname{rank}_{\mathbb{F}}(T_A^3) \le \left(\frac{n}{|A|}\right)^2 |A|^{7/4} = \frac{n^2}{|A|^{1/4}}.$$
Applying Lemma 1.3 gives, for every $d \ge 3$:
- Via Lemma 1.3(1): $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le n^{d-3} R_3 \le \dfrac{n^{d-1}}{|A|^{1/4}}$.
- Via Lemma 1.3(2): for even $d = 2m$, $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le R_3^m \le \left(\dfrac{n}{|A|^{1/8}}\right)^d \le |A|^{1/8} \left(\dfrac{n}{|A|^{1/8}}\right)^d$; for odd $d = 2m + 1$,
  $$\operatorname{rank}_{\mathbb{F}}(T_G^d) \le n \cdot R_3^m \le n \cdot \left(\frac{n^2}{|A|^{1/4}}\right)^{(d-1)/2} = |A|^{1/8} \left(\frac{n}{|A|^{1/8}}\right)^d.$$
Substituting Lemma 1.4 gives $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le n^{d-1} \big(2(\log_2\log_2 n)^2 / \log_2 n\big)^{1/4} = o(n^{d-1})$ for all $n \ge 16$ (and $n^{d-1} \cdot 2^{-\Omega(\sqrt{\log_2 n})}$ via Pyber 1997), and substituting $|A| \ge 2$ gives $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le 2^{1/8} (2^{-1/8} n)^d$ for all $n \ge 2$ and all $d \ge 3$. $\square$

---

## 5. Proof of Theorem 2 (Coprime Small-Field Bound Matching `thm:repthyrank`)

**Theorem 2.** Let $\mathbb{F}_q$ be any finite field, $G$ any finite group with $\operatorname{char}(\mathbb{F}_q) \nmid |G|$, and $d \ge 2$. Setting $r := \max\big(1, \lceil \log_q(d(|G|-1) + 1) \rceil\big)$, we have
$$\operatorname{rank}_{\mathbb{F}_q}(T_G^d) \le d \cdot r^{d-1} \cdot |G|^{d/2}.$$

*Proof.* Since $\operatorname{char}(\mathbb{F}_q) \nmid |G|$, Maschke's theorem implies that the finite-dimensional group algebra $\mathbb{F}_q[G]$ is semisimple. By the Artin–Wedderburn theorem, $\mathbb{F}_q[G] \cong \bigoplus_{i=1}^s M_{n_i}(D_i)$ where each $D_i$ is a finite division ring containing $\mathbb{F}_q$ in its center. By Wedderburn's Little Theorem, each finite division ring $D_i$ is a finite field extension $\mathbb{F}_{q^{e_i}}$ of $\mathbb{F}_q$ ($e_i \ge 1$). Counting $\mathbb{F}_q$-dimensions gives
$$\sum_{i=1}^s e_i n_i^2 = |G|.$$
Let $\phi : \mathbb{F}_q[G] \xrightarrow{\sim} \bigoplus_{i=1}^s M_{n_i}(\mathbb{F}_{q^{e_i}})$ be this $\mathbb{F}_q$-algebra isomorphism, writing $\phi(g) = (A_1(g), \dots, A_s(g))$. Let $\tau : \mathbb{F}_q[G] \to \mathbb{F}_q$ be the $\mathbb{F}_q$-linear functional extracting the coefficient of $1_G$, so $T_G^d(g_1, \dots, g_d) = \tau(g_1 \cdots g_d)$. Pulling $\tau$ back along $\phi^{-1}$ yields $\mathbb{F}_q$-linear functionals $\tau_i : M_{n_i}(\mathbb{F}_{q^{e_i}}) \to \mathbb{F}_q$ such that
$$T_G^d(g_1, \dots, g_d) = \sum_{i=1}^s \tau_i\big(A_i(g_1) A_i(g_2) \cdots A_i(g_d)\big).$$
Since $\mathbb{F}_{q^{e_i}} / \mathbb{F}_q$ is a finite separable field extension, its field trace $\operatorname{Tr}_i := \operatorname{Tr}_{\mathbb{F}_{q^{e_i}}/\mathbb{F}_q} : \mathbb{F}_{q^{e_i}} \to \mathbb{F}_q$ is not identically zero; hence $(x, y) \mapsto \operatorname{Tr}_i(xy)$ is a nondegenerate $\mathbb{F}_q$-bilinear form on $\mathbb{F}_{q^{e_i}}$, and $(X, Y) \mapsto \operatorname{Tr}_i(\operatorname{Tr}_{M_{n_i}}(XY))$ is a nondegenerate $\mathbb{F}_q$-bilinear form on $M_{n_i}(\mathbb{F}_{q^{e_i}})$. Therefore, for each $i$ there exists a matrix $C_i \in M_{n_i}(\mathbb{F}_{q^{e_i}})$ such that $\tau_i(X) = \operatorname{Tr}_i(\operatorname{Tr}_{M_{n_i}}(C_i X))$.

Setting $\tilde{A}_{i,1}(g_1) := C_i A_i(g_1)$ and $\tilde{A}_{i,j}(g_j) := A_i(g_j)$ for $2 \le j \le d$, expanding the matrix trace gives
$$\tau_i\big(A_i(g_1) \cdots A_i(g_d)\big) = \sum_{k_1, \dots, k_d = 1}^{n_i} \operatorname{Tr}_i\!\left(\tilde{A}_{i,1}(g_1)_{k_1, k_2} \tilde{A}_{i,2}(g_2)_{k_2, k_3} \cdots \tilde{A}_{i,d}(g_d)_{k_d, k_1}\right).$$
For fixed $i$ and fixed $(k_1, \dots, k_d) \in [n_i]^d$, the summand is obtained by composing $\mathbb{F}_q$-linear maps with the $d$-linear map $\mu_{e_i}^d : (\mathbb{F}_{q^{e_i}})^d \to \mathbb{F}_q$, $(x_1, \dots, x_d) \mapsto \operatorname{Tr}_i(x_1 \cdots x_d)$. We bound $\operatorname{rank}_{\mathbb{F}_q}(\mu_e^d)$ for any $e \ge 1$:
- If $e = 1$, $\operatorname{rank}_{\mathbb{F}_q}(\mu_1^d) = 1 \le d \cdot 1 \cdot r^{d-1}$.
- If $e \ge 2$, write $\mathbb{F}_{q^e} \cong \mathbb{F}_q[t]/(P(t))$ with $\deg P = e$, identifying each $x_j \in \mathbb{F}_{q^e}$ with a polynomial $f_j(t) = \sum_{a=0}^{e-1} x_{j,a} t^a \in \mathbb{F}_q[t]$ of degree $\le e - 1$. Then $\operatorname{Tr}_i(x_1 \cdots x_d)$ is an $\mathbb{F}_q$-linear combination of the $d(e-1) + 1$ coefficients of $F(t) := \prod_{j=1}^d f_j(t)$ (of degree $\le d(e-1)$). Since $e \le |G|$, we have $q^r \ge d(|G|-1) + 1 \ge d(e-1) + 1$, so the extension field $\mathbb{K} := \mathbb{F}_{q^r}$ contains $d(e-1) + 1$ distinct elements $\beta_0, \dots, \beta_{d(e-1)} \in \mathbb{K}$. By Vandermonde (Lagrange) interpolation over $\mathbb{K}$, each coefficient of $F(t)$ — and hence $\operatorname{Tr}_i(x_1 \cdots x_d)$ — is a fixed $\mathbb{K}$-linear combination of the $d(e-1) + 1$ evaluations $F(\beta_\ell) = \prod_{j=1}^d f_j(\beta_\ell)$ ($\ell = 0, \dots, d(e-1)$), each of which is a simple tensor over $\mathbb{K}$. Thus $\operatorname{rank}_{\mathbb{K}}(\mu_e^d) \le d(e-1) + 1 \le d e$. Applying Lemma 0.2 gives $\operatorname{rank}_{\mathbb{F}_q}(\mu_e^d) \le r^{d-1} d e$.

Summing over all $i \in [s]$ and all $n_i^d$ index tuples $(k_1, \dots, k_d)$ gives
$$\operatorname{rank}_{\mathbb{F}_q}(T_G^d) \le d \cdot r^{d-1} \sum_{i=1}^s e_i n_i^d.$$
Finally, since $e_i \ge 1$ and $\sum_{i=1}^s e_i n_i^2 = |G|$, every $n_i$ satisfies $n_i \le (|G|/e_i)^{1/2} \le |G|^{1/2}$, whence
$$\sum_{i=1}^s e_i n_i^d = \sum_{i=1}^s (e_i n_i^2) n_i^{d-2} \le \left(\sum_{i=1}^s e_i n_i^2\right) |G|^{(d-2)/2} = |G|^{d/2}. \qquad \square$$

---

## 6. Proof of Theorem 3 (Iwahori–Hecke Deformation + Interpolation for $S_n$ and $A_n$ Over Every Field)

When $\operatorname{char}(\mathbb{F}) \le n$, the group algebra $\mathbb{F}[S_n]$ is non-semisimple (for $n \ge 4$ over $\mathbb{F}_2$, its blocks have wild representation type and $\dim(\mathbb{F}_2[S_n]/J) = o(n!)$). We overcome this completely by embedding $\mathbb{F}[S_n]$ as the $q = 1$ specialization of the Iwahori–Hecke algebra $\mathcal{H}_q(S_n)$ over $\mathbb{F}[q]$, proving from first principles that $\mathcal{H}_\alpha(S_n) \cong \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{K})$ is split semisimple at every generic parameter $\alpha$ in a small extension $\mathbb{K}/\mathbb{F}$, bounding each specialized tensor by $\sum_{\lambda \vdash n} (f^\lambda)^d \le (n!)^{d/2}$, and recovering $q = 1$ by Lagrange interpolation plus Lemma 0.2.

### Lemma 3.1 (Explicit Free Basis & Specialization of $\mathcal{H}_q(S_n)$ Over Any Field $\mathbb{F}$)

Let $n \ge 2$, let $\mathbb{F}$ be any field, and let $s_1, \dots, s_{n-1}$ be the adjacent transpositions $s_i = (i\;\; i+1)$ generating $S_n$, with Coxeter length $\ell(w) = |\{(a, b) : 1 \le a < b \le n,\, w(a) > w(b)\}| \le \binom{n}{2}$. There exists a unital associative $\mathbb{F}[q]$-algebra $\mathcal{H}_q(S_n)$ that is free of rank $n!$ over $\mathbb{F}[q]$ with basis $\{T_w : w \in S_n\}$ ($T_{\mathrm{id}} = 1$) satisfying:
1. *(Multiplication rule)* For every $i \in [n-1]$ and $w \in S_n$,
   $$T_{s_i} T_w = \begin{cases} T_{s_i w} & \text{if } \ell(s_i w) > \ell(w), \\ q T_{s_i w} + (q - 1) T_w & \text{if } \ell(s_i w) < \ell(w). \end{cases}$$
2. *(Presentation)* The generators $T_{s_1}, \dots, T_{s_{n-1}}$ satisfy the quadratic relations $(T_{s_i} - q)(T_{s_i} + 1) = 0$, the commutation relations $T_{s_i} T_{s_j} = T_{s_j} T_{s_i}$ ($|i-j| \ge 2$), and the braid relations $T_{s_i} T_{s_{i+1}} T_{s_i} = T_{s_{i+1}} T_{s_i} T_{s_{i+1}}$ ($1 \le i \le n-2$). Moreover, for any reduced expression $w = s_{i_1} \cdots s_{i_k}$ ($k = \ell(w)$), $T_w = T_{s_{i_1}} \cdots T_{s_{i_k}}$.
3. *(Degree & Specialization)* For any $d \ge 2$ and any $w_1, \dots, w_d \in S_n$, writing $T_{w_1} \cdots T_{w_d} = \sum_{u \in S_n} P_u(w_1, \dots, w_d; q)\, T_u$ with $P_u \in \mathbb{F}[q]$, the polynomial $H_q^d(w_1, \dots, w_d) := P_{\mathrm{id}}(w_1, \dots, w_d; q) \in \mathbb{F}[q]$ has degree at most $D := (d-1)\binom{n}{2}$ in $q$, and satisfies
   $$H_1^d(w_1, \dots, w_d) = T_{S_n}^d(w_1, \dots, w_d).$$

*Proof.* Let $V := \bigoplus_{w \in S_n} \mathbb{F}[q] \cdot e_w$ be the free $\mathbb{F}[q]$-module of rank $n!$. For each $i \in [n-1]$, define $\mathbb{F}[q]$-linear endomorphisms $L_i, R_i \in \operatorname{End}_{\mathbb{F}[q]}(V)$ on basis vectors by
$$L_i(e_w) = \begin{cases} e_{s_i w} & \text{if } \ell(s_i w) > \ell(w), \\ q e_{s_i w} + (q - 1) e_w & \text{if } \ell(s_i w) < \ell(w), \end{cases} \qquad
R_i(e_w) = \begin{cases} e_{w s_i} & \text{if } \ell(w s_i) > \ell(w), \\ q e_{w s_i} + (q - 1) e_w & \text{if } \ell(w s_i) < \ell(w). \end{cases}$$

**Claim: $L_i R_j = R_j L_i$ for all $i, j \in [n-1]$.**  
Fix $w \in S_n$. Note that $\ell(s_i u) = \ell(u) \pm 1$ and $\ell(u s_j) = \ell(u) \pm 1$ for every $u \in S_n$ (multiplying by an adjacent transposition changes the inversion count by $\pm 1$). Consider the four sign cases for $(\ell(s_i w) - \ell(w),\, \ell(w s_j) - \ell(w)) \in \{+1, -1\}^2$:
- *(Case $+1, +1$):* If $\ell(s_i w s_j) = \ell(w) + 2$, then $L_i R_j(e_w) = e_{s_i w s_j} = R_j L_i(e_w)$. Otherwise $\ell(s_i w s_j) = \ell(w)$: we check that $\ell(s_i w) = \ell(w)+1 = \ell(w s_j)$ and $\ell(s_i w s_j) = \ell(w)$ forces $s_i w = w s_j$! Indeed, $\ell(w s_j) > \ell(w)$ means $w(j) < w(j+1)$, while $\ell(s_i(w s_j)) < \ell(w s_j)$ means the pair $(i, i+1)$ is inverted in $w s_j$ (so $(w s_j)^{-1}(i) > (w s_j)^{-1}(i+1)$) whereas $(i, i+1)$ is NOT inverted in $w$ (since $\ell(s_i w) > \ell(w)$, so $w^{-1}(i) < w^{-1}(i+1)$). Swapping positions $j$ and $j+1$ in $w^{-1}$ reverses the relative order of $w^{-1}(i)$ and $w^{-1}(i+1)$ if and only if $\{w^{-1}(i), w^{-1}(i+1)\} = \{j, j+1\}$, i.e., $w(j) = i$ and $w(j+1) = i+1$, which means $s_i w = w s_j$! In that case, $L_i R_j(e_w) = L_i(e_{w s_j}) = L_i(e_{s_i w}) = q e_w + (q-1) e_{s_i w} = q e_w + (q-1) e_{w s_j} = R_j(e_{s_i w}) = R_j L_i(e_w)$.
- *(Case $-1, -1$):* If $\ell(s_i w s_j) = \ell(w) - 2$, direct expansion gives $q^2 e_{s_i w s_j} + q(q-1)(e_{s_i w} + e_{w s_j}) + (q-1)^2 e_w$ for both sides. Otherwise $\ell(s_i w s_j) = \ell(w)$, meaning $w(j) > w(j+1)$ and swapping positions $j, j+1$ in $w^{-1}$ un-inverts $(i, i+1)$; this forces $w(j) = i+1$ and $w(j+1) = i$, i.e., $s_i w = w s_j$, in which case $\ell(s_i(s_i w)) = \ell(w) > \ell(s_i w)$ so both $L_i R_j(e_w)$ and $R_j L_i(e_w)$ evaluate to $q e_w + (q-1)(q e_{s_i w} + (q-1) e_w) = (q^2 - q + 1) e_w + q(q-1) e_{s_i w}$.
- *(Case $+1, -1$):* Here $\ell(s_i w) = \ell(w) + 1$ and $\ell(w s_j) = \ell(w) - 1$, so $w(j) > w(j+1)$ while $w^{-1}(i) < w^{-1}(i+1)$; thus $\{w(j), w(j+1)\} \neq \{i, i+1\}$, so $s_i w \neq w s_j$, and the parity of $\ell$ forces $\ell(s_i w s_j) = \ell(w)$. Hence $L_i(e_{w s_j}) = e_{s_i w s_j}$ (since $\ell(s_i w s_j) = \ell(w) > \ell(w s_j)$) and $R_j(e_{s_i w}) = q e_{s_i w s_j} + (q-1) e_{s_i w}$ (since $\ell(s_i w s_j) = \ell(w) < \ell(s_i w)$). Therefore $L_i R_j(e_w) = L_i(q e_{w s_j} + (q-1) e_w) = q e_{s_i w s_j} + (q-1) e_{s_i w} = R_j(e_{s_i w}) = R_j L_i(e_w)$.
- *(Case $-1, +1$):* Symmetric to $(+1, -1)$. This proves $L_i R_j = R_j L_i$.

Now let $\mathcal{H}_q(S_n) \subseteq \operatorname{End}_{\mathbb{F}[q]}(V)$ be the $\mathbb{F}[q]$-subalgebra generated by $L_1, \dots, L_{n-1}$. Because every $L_i$ commutes with every $R_j$, every element $A \in \mathcal{H}_q(S_n)$ commutes with every $R_u := R_{j_1} \cdots R_{j_m}$ (for any word $u = s_{j_1} \cdots s_{j_m}$). In particular, since $e_u = R_{j_m} \cdots R_{j_1}(e_{\mathrm{id}})$ for any reduced word $u = s_{j_1} \cdots s_{j_m}$, the action of $A \in \mathcal{H}_q(S_n)$ on all of $V$ is **uniquely determined by $A(e_{\mathrm{id}})$**:
$$A(e_u) = A(R_{j_m} \cdots R_{j_1}(e_{\mathrm{id}})) = R_{j_m} \cdots R_{j_1}(A(e_{\mathrm{id}})).$$
For each $w \in S_n$ and any reduced word $w = s_{i_1} \cdots s_{i_k}$, define $T_w := L_{i_1} \cdots L_{i_k} \in \mathcal{H}_q(S_n)$. By induction on $k$, $T_w(e_{\mathrm{id}}) = e_w$; hence $T_w$ is independent of the choice of reduced word, the map $\mathcal{H}_q(S_n) \to V$, $A \mapsto A(e_{\mathrm{id}})$ is an $\mathbb{F}[q]$-module isomorphism, and $\{T_w : w \in S_n\}$ is a free $\mathbb{F}[q]$-basis of $\mathcal{H}_q(S_n)$!

Property (1) follows immediately by evaluating both sides on $e_{\mathrm{id}}$: $(T_{s_i} T_w)(e_{\mathrm{id}}) = L_i(e_w)$. Property (2) follows by checking the relations on $e_{\mathrm{id}}$: $(L_i - q)(L_i + 1)(e_{\mathrm{id}}) = (L_i - q)(e_{s_i} + e_{\mathrm{id}}) = (q e_{\mathrm{id}} + (q-1) e_{s_i} + e_{s_i}) - q(e_{s_i} + e_{\mathrm{id}}) = 0$, while $L_i L_j(e_{\mathrm{id}}) = e_{s_i s_j} = e_{s_j s_i} = L_j L_i(e_{\mathrm{id}})$ ($|i-j|\ge 2$) and $L_i L_{i+1} L_i(e_{\mathrm{id}}) = e_{s_i s_{i+1} s_i} = e_{s_{i+1} s_i s_{i+1}} = L_{i+1} L_i L_{i+1}(e_{\mathrm{id}})$.

For Property (3), start from $T_{w_1}$ (polynomial degree $0$ in $q$) and left- or right-multiply sequentially by $T_{w_2}, \dots, T_{w_d}$. Writing each $T_{w_j}$ ($j \ge 2$) as a product of $\ell(w_j) \le \binom{n}{2}$ generators $T_{s_i}$, each application of the rule (1) (or its right-multiplication twin) increases the $q$-degree of basis coefficients by at most $1$. After at most $(d-1)\binom{n}{2}$ steps, every coefficient $P_u(w_1, \dots, w_d; q)$ has degree at most $D = (d-1)\binom{n}{2}$ in $q$. At $q = 1$, rule (1) reduces to $T_{s_i} T_w = T_{s_i w}$ unconditionally, so $T_{w_1} \cdots T_{w_d}\big|_{q=1} = T_{w_1 \cdots w_d}$, giving $H_1^d(w_1, \dots, w_d) = \llbracket w_1 \cdots w_d = \mathrm{id} \rrbracket = T_{S_n}^d(w_1, \dots, w_d)$. $\square$

### Lemma 3.2 (Young's Seminormal Representations Over Arbitrary Fields)

Let $\mathbb{K}$ be any field and $\alpha \in \mathbb{K}^\times$ satisfy $\alpha^k \neq 1$ for all $1 \le k \le 2n - 2$. For each partition $\lambda \vdash n$, let $\mathrm{SYT}(\lambda)$ be the set of $f^\lambda := |\mathrm{SYT}(\lambda)|$ standard Young tableaux of shape $\lambda$ (filled with $1, \dots, n$, increasing across rows and down columns). For $T \in \mathrm{SYT}(\lambda)$ and $k \in [n]$, define the **content** $c_T(k) := \operatorname{col}_T(k) - \operatorname{row}_T(k) \in \{-(n-1), \dots, n-1\}$.

For each $i \in [n-1]$, define a linear operator $\rho_{\lambda,\alpha}(T_{s_i}) \in \operatorname{End}_{\mathbb{K}}(\mathbb{K}^{\mathrm{SYT}(\lambda)})$ on the basis $\{v_T : T \in \mathrm{SYT}(\lambda)\}$ by setting $d := c_T(i+1) - c_T(i) \in \mathbb{Z} \setminus \{0\}$ ($1 \le |d| \le n-1$) and
$$\rho_{\lambda,\alpha}(T_{s_i}) v_T := a_T(i)\, v_T + \begin{cases} 0 & \text{if } |d| = 1, \\ v_{s_i T} & \text{if } d \le -2, \\ w_\alpha(d)\, v_{s_i T} & \text{if } d \ge 2, \end{cases}$$
where $s_i T$ is obtained from $T$ by swapping $i$ and $i+1$, and
$$a_T(i) := \frac{\alpha^d(\alpha - 1)}{\alpha^d - 1}, \qquad w_\alpha(d) := \frac{\alpha(\alpha^{d+1} - 1)(\alpha^{d-1} - 1)}{(\alpha^d - 1)^2}.$$
Then $\rho_{\lambda,\alpha}$ is well-defined and extends uniquely to a unital $\mathbb{K}$-algebra homomorphism $\rho_{\lambda,\alpha} : \mathcal{H}_\alpha(S_n) \to M_{f^\lambda}(\mathbb{K})$ (where $\mathcal{H}_\alpha(S_n) := \mathcal{H}_q(S_n) \otimes_{\mathbb{F}[q]} \mathbb{K}$ via $q \mapsto \alpha$).

*Proof.* First check well-definedness: in any standard Young tableau $T$, two consecutive numbers $i, i+1$ cannot lie on the same diagonal (if $(r,c)$ and $(r+m, c+m)$ with $m \ge 1$ both lie in $\lambda$, then $(r, c+1)$ and $(r+1, c)$ lie strictly between them in any SYT, forcing their labels to differ by at least $3$). Hence $d = c_T(i+1) - c_T(i) \neq 0$, and $1 \le |d| \le n - 1$, so $\alpha^d - 1 \neq 0$ by our hypothesis on $\alpha$. Moreover:
- $|d| = 1$ iff $i$ and $i+1$ lie in the same row ($d = 1$, where $a_T(i) = \alpha$) or same column ($d = -1$, where $a_T(i) = -1$);
- $|d| \ge 2$ iff $i$ and $i+1$ lie in different rows and columns, in which case $s_i T \in \mathrm{SYT}(\lambda)$ is a valid standard Young tableau with $c_{s_i T}(i+1) - c_{s_i T}(i) = -d$. Also $w_\alpha(d) \neq 0$ since $1 \le d-1 < d+1 \le n \le 2n - 2$ (for $n \ge 2$), so $\alpha^{d \pm 1} \neq 1$.

Now verify the defining relations of $\mathcal{H}_\alpha(S_n)$:
1. *(Quadratic relation)* On each 1-dimensional invariant space ($|d| = 1$), $\rho_{\lambda,\alpha}(T_{s_i})$ acts as $\alpha$ or $-1$, annihilating $(X - \alpha)(X + 1)$. On each 2-dimensional invariant pair $\{v_T, v_{s_i T}\}$ ($d \le -2$, $d' = -d \ge 2$), the $2 \times 2$ matrix is $\begin{pmatrix} a & w \\ 1 & a' \end{pmatrix}$ with $a = \frac{\alpha - 1}{1 - \alpha^{d'}}$, $a' = \frac{\alpha^{d'}(\alpha - 1)}{\alpha^{d'} - 1}$, and $w = w_\alpha(d')$. Direct algebra over $\mathbb{Z}[\alpha, \alpha^{d'}][(\alpha^{d'}-1)^{-1}]$ gives
   $$a + a' = \frac{(\alpha^{d'} - 1)(\alpha - 1)}{\alpha^{d'} - 1} = \alpha - 1, \qquad a a' - w = \frac{-\alpha^{d'}(\alpha - 1)^2 - \alpha(\alpha^{d'+1}-1)(\alpha^{d'-1}-1)}{(\alpha^{d'}-1)^2} = -\alpha,$$
   so its characteristic polynomial is $X^2 - (\alpha - 1) X - \alpha = (X - \alpha)(X + 1)$, hence $(T_{s_i} - \alpha)(T_{s_i} + 1) = 0$.
2. *(Commutation $|i - j| \ge 2$)* The sets $\{i, i+1\}$ and $\{j, j+1\}$ are disjoint, so swapping $i \leftrightarrow i+1$ does not change the positions or contents of $j, j+1$ and vice versa. Hence $a_{s_j T}(i) = a_T(i)$ and the off-diagonal weights commute identically on every $\le 4$-dimensional orbit.
3. *(Braid relation $T_{s_i} T_{s_{i+1}} T_{s_i} = T_{s_{i+1}} T_{s_i} T_{s_{i+1}}$)* Fix $T \in \mathrm{SYT}(\lambda)$ and consider the invariant subspace $W$ spanned by the orbit $\{w T : w \in \langle s_i, s_{i+1} \rangle \cong S_3\} \cap \mathrm{SYT}(\lambda)$. Because the three consecutive entries $\{i, i+1, i+2\}$ occupy three distinct boxes of $\lambda$ with pairwise distinct contents (again, two boxes on the same diagonal have at least two boxes between them in every SYT, so their labels differ by $\ge 3$), the geometry of these three boxes falls into exactly four isomorphism types:
   - $\dim W = 1$ (all three in one row or one column): both operators act as $\alpha$ or both as $-1$; trivial.
   - $\dim W = 2$ (a 3-box hook $\{(r,c), (r,c+1), (r+1,c)\}$ or dual hook $\{(r-1,c+1), (r,c), (r,c+1)\}$): contents are $\{c_0 - 1, c_0, c_0 + 1\}$, giving the $2 \times 2$ matrices $T_1 = \begin{pmatrix} \alpha & 0 \\ 0 & -1 \end{pmatrix}$ and $T_2 = \begin{pmatrix} \frac{-1}{\alpha+1} & \frac{\alpha(\alpha^3-1)(\alpha-1)}{(\alpha^2-1)^2} \\ 1 & \frac{\alpha^2}{\alpha+1} \end{pmatrix}$ (or with $T_1, T_2$ swapped), which satisfy $T_1 T_2 T_1 = T_2 T_1 T_2$ identically in $\mathbb{Z}[\alpha][(\alpha+1)^{-1}]$.
   - $\dim W = 3$ (two boxes adjacent in a row or column with contents $c, c \pm 1$, and a third box in a different row and column with content $c'$): setting $x := \alpha^{c' - c}$, the $3 \times 3$ matrices of $T_{s_i}$ and $T_{s_{i+1}}$ depend solely on the rational functions of $(\alpha, x)$ (four subcases: row/column $\times$ $c' < c$ or $c' > c$), and satisfy $T_1 T_2 T_1 = T_2 T_1 T_2$ as exact rational identities over $\mathbb{Z}(\alpha, x)$ (verified symbolically in `verify.py` Suite 1).
   - $\dim W = 6$ (three boxes in pairwise distinct rows and columns with contents $c_1 > c_2 > c_3$): setting $x := \alpha^{c_1 - c_2}$ and $y := \alpha^{c_2 - c_3}$ (so $\alpha^{c_1 - c_3} = xy$), the $6 \times 6$ matrices of $T_{s_i}$ and $T_{s_{i+1}}$ are universal rational functions of $(\alpha, x, y)$ satisfying $T_1 T_2 T_1 = T_2 T_1 T_2$ identically over $\mathbb{Z}(\alpha, x, y)$ (verified symbolically in `verify.py` Suite 1).

Since every denominator dividing these rational identities is a product of $(\alpha^d - 1)$ with $1 \le |d| \le n - 1$, all of which are nonzero in $\mathbb{K}$, the homomorphism $\rho_{\lambda,\alpha} : \mathcal{H}_\alpha(S_n) \to M_{f^\lambda}(\mathbb{K})$ is well-defined! $\square$

### Lemma 3.3 (Split Semisimplicity Isomorphism $\mathcal{H}_\alpha(S_n) \xrightarrow{\sim} \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{K})$)

Under the hypotheses of Lemma 3.2 ($\alpha \in \mathbb{K}^\times$ with $\alpha^k \neq 1$ for all $1 \le k \le 2n - 2$), the product algebra homomorphism
$$\Phi_\alpha := \bigoplus_{\lambda \vdash n} \rho_{\lambda, \alpha} \;:\; \mathcal{H}_\alpha(S_n) \longrightarrow \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{K})$$
is an isomorphism of $\mathbb{K}$-algebras.

*Proof.* Define the multiplicative **Jucys–Murphy elements** $J_1, \dots, J_n \in \mathcal{H}_\alpha(S_n)$ inductively by
$$J_1 := 1, \qquad J_{k+1} := \alpha^{-1} T_{s_k} J_k T_{s_k} \quad (1 \le k \le n - 1).$$

**Step 1 (Eigenvalues of $J_k$):** We show by induction on $k$ that for every $\lambda \vdash n$ and every $T \in \mathrm{SYT}(\lambda)$,
$$\rho_{\lambda,\alpha}(J_k) v_T = \alpha^{c_T(k)} v_T.$$
For $k = 1$, box $1$ is always at $(1,1)$ with content $c_T(1) = 0$, so $J_1 v_T = v_T = \alpha^0 v_T$. Assuming the claim for $k$, fix $T \in \mathrm{SYT}(\lambda)$ and let $d = c_T(k+1) - c_T(k)$:
- If $d = 1$ (same row): $\alpha^{-1} T_{s_k} J_k T_{s_k} v_T = \alpha^{-1} \cdot \alpha \cdot \alpha^{c_T(k)} \cdot \alpha v_T = \alpha^{c_T(k) + 1} v_T = \alpha^{c_T(k+1)} v_T$.
- If $d = -1$ (same column): $\alpha^{-1} T_{s_k} J_k T_{s_k} v_T = \alpha^{-1}(-1) \alpha^{c_T(k)}(-1) v_T = \alpha^{c_T(k) - 1} v_T = \alpha^{c_T(k+1)} v_T$.
- If $|d| \ge 2$: on the 2-dimensional subspace spanned by $(v_T, v_{s_k T})$, let $z_1 = \alpha^{c_T(k)}$ and $z_2 = \alpha^{c_T(k+1)} = \alpha^d z_1$. With $T_{s_k} = \begin{pmatrix} a & b \\ c & a' \end{pmatrix}$ where $a = \frac{\alpha^d(\alpha-1)}{\alpha^d - 1}$, $a' = \frac{\alpha-1}{1-\alpha^d}$, and $bc = w_\alpha(d) = \frac{\alpha(\alpha^{d+1}-1)(\alpha^{d-1}-1)}{(\alpha^d - 1)^2}$, we compute directly:
  - Off-diagonal entries of $T_{s_k} \operatorname{diag}(z_1, z_2) T_{s_k}$: both are multiples of $z_1(a + \alpha^d a') = z_1\big(\frac{\alpha^d(\alpha-1)}{\alpha^d - 1} + \frac{\alpha^d(\alpha-1)}{1 - \alpha^d}\big) = 0$.
  - $(1,1)$ entry divided by $\alpha$: $\alpha^{-1} z_1 (a^2 + \alpha^d bc) = \alpha^{-1} z_1 \frac{\alpha^{2d}(\alpha-1)^2 + \alpha^{d+1}(\alpha^{d+1}-1)(\alpha^{d-1}-1)}{(\alpha^d - 1)^2} = \alpha^{-1} z_1 \frac{\alpha^{d+1}(\alpha^d - 1)^2}{(\alpha^d - 1)^2} = \alpha^d z_1 = z_2 = \alpha^{c_T(k+1)}$.
  - $(2,2)$ entry divided by $\alpha$: by symmetry $d \mapsto -d$, equals $z_1 = \alpha^{c_{s_k T}(k+1)}$.

This completes Step 1.

**Step 2 (Separation of all tableaux):** We claim that the joint eigenvalue tuples $\big(\alpha^{c_T(1)}, \dots, \alpha^{c_T(n)}\big) \in (\mathbb{K}^\times)^n$ are **pairwise distinct** as $(\lambda, T)$ ranges over $\bigsqcup_{\lambda \vdash n} \mathrm{SYT}(\lambda)$. First, since $c_T(k) \in \{-(n-1), \dots, n-1\}$, any two distinct contents differ by an integer in $\{-(2n-2), \dots, 2n-2\} \setminus \{0\}$, so $\alpha^k \neq 1$ ($1 \le k \le 2n-2$) makes $c \mapsto \alpha^c$ injective on all contents. Thus it suffices to show $(c_T(1), \dots, c_T(n))$ uniquely determines $(\lambda, T)$. Reconstruct $T$ inductively by placing $1, 2, \dots, n$: box $1$ is uniquely $(1,1)$; once boxes $1, \dots, k-1$ form a Young diagram $\mu \vdash (k-1)$, box $k$ must be an *addable corner* of $\mu$. No two distinct addable corners $(r_1, c_1)$ and $(r_2, c_2)$ of $\mu$ can share the same content $c_1 - r_1 = c_2 - r_2$: assuming $r_1 < r_2$ forces $c_1 < c_2$, and since $(r_2, c_2)$ is an addable corner with $r_2 \ge 2$, the box $(r_2 - 1, c_2)$ belongs to $\mu$; because $\mu$ is closed under decreasing coordinates and $r_1 \le r_2 - 1$, $c_1 < c_2$, this forces $(r_1, c_1) \in \mu$, contradicting $(r_1, c_1) \notin \mu$.

Defining the ordered product in $\mathcal{H}_\alpha(S_n)$
$$E_{\lambda, T} := \prod_{k=1}^n \prod_{\substack{c = -(n-1) \\ c \neq c_T(k)}}^{n-1} \frac{J_k - \alpha^c}{\alpha^{c_T(k)} - \alpha^c} \in \mathcal{H}_\alpha(S_n),$$
applying the algebra homomorphism $\Phi_\alpha$ evaluates each factor diagonally on every basis vector $v_{T'}$ ($T' \in \mathrm{SYT}(\mu)$) by Step 1 (so the images $\Phi_\alpha(J_k)$ commute), mapping $E_{\lambda, T}$ to the diagonal matrix unit $E_{T, T}^{(\lambda)}$ (nonzero only in block $\lambda$, entry $(T, T)$).

**Step 3 (Connectivity of the SYT graph & surjectivity):** For each fixed $\lambda \vdash n$, define the graph $\mathcal{G}_\lambda$ on $\mathrm{SYT}(\lambda)$ with an edge $T \sim s_i T$ whenever $s_i T \in \mathrm{SYT}(\lambda)$. We show $\mathcal{G}_\lambda$ is connected. Let $T_\lambda \in \mathrm{SYT}(\lambda)$ be the row-reading tableau (entries $1, \dots, n$ increasing left-to-right, top-to-bottom), and for each box $b \in \lambda$ let $\operatorname{idx}(b) \in [n]$ be its entry in $T_\lambda$. For any $T \in \mathrm{SYT}(\lambda)$, define the permutation $\pi_T \in S_n$ by $\pi_T(k) := \operatorname{idx}(\text{box of } k \text{ in } T)$. If $T \neq T_\lambda$, then $\pi_T \neq \mathrm{id}$, so $\pi_T$ has a descent: some $i \in [n-1]$ with $\pi_T(i) > \pi_T(i+1)$. Because $T$ increases left-to-right across rows and top-to-bottom down columns, $i$ and $i+1$ cannot lie in the same row or the same column (both would force $\pi_T(i) < \pi_T(i+1)$). Thus $s_i T \in \mathrm{SYT}(\lambda)$ is a neighbor of $T$ with strictly fewer inversions $\ell(\pi_{s_i T}) = \ell(\pi_T) - 1$. By induction on $\ell(\pi_T)$, every $T \in \mathrm{SYT}(\lambda)$ is connected to $T_\lambda$ in $\mathcal{G}_\lambda$.

For every edge $T \sim s_i T$ in $\mathcal{G}_\lambda$, the off-diagonal entries of $\rho_{\lambda,\alpha}(T_{s_i})$ between $T$ and $s_i T$ are $1$ and $w_\alpha(|d|) \neq 0$, so both $E_{T, T}^{(\lambda)} \rho_{\lambda,\alpha}(T_{s_i}) E_{s_i T, s_i T}^{(\lambda)}$ and $E_{s_i T, s_i T}^{(\lambda)} \rho_{\lambda,\alpha}(T_{s_i}) E_{T, T}^{(\lambda)}$ are nonzero scalar multiples of $E_{T, s_i T}^{(\lambda)}$ and $E_{s_i T, T}^{(\lambda)}$. Multiplying along paths in the connected graph $\mathcal{G}_\lambda$ produces every matrix unit $E_{T, T'}^{(\lambda)}$ in $\Phi_\alpha(\mathcal{H}_\alpha(S_n))$. Hence $\Phi_\alpha$ is surjective.

Finally, $\dim_{\mathbb{K}} \mathcal{H}_\alpha(S_n) = n!$ (by Lemma 3.1) and $\dim_{\mathbb{K}} \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{K}) = \sum_{\lambda \vdash n} (f^\lambda)^2 = n!$ (by the Robinson–Schensted bijection, or simply because over $\mathbb{C}$ the same sum is $\dim \mathbb{C}[S_n] = n!$). A surjective linear map between spaces of equal finite dimension is an isomorphism. $\square$

### Proof of Theorem 3

Let $n \ge 2$, $d \ge 2$, and set $D := (d-1)\binom{n}{2}$. Let $\mathbb{K} := \mathbb{F}$ if $\mathbb{F}$ is infinite ($r = 1$), or $\mathbb{K} := \mathbb{F}_{q^r}$ with $r := \max\big(1, \lceil \log_q(D + 2n^2) \rceil\big)$ if $\mathbb{F} = \mathbb{F}_q$ is finite.

The number of elements $\alpha \in \mathbb{K}$ failing the hypothesis of Lemma 3.2 ($\alpha = 0$, or $\alpha^k = 1$ for some $1 \le k \le 2n - 2$) is at most
$$1 + \sum_{k=1}^{2n-2} k = 1 + (n-1)(2n-1) = 2n^2 - 3n + 2.$$
For all $n \ge 2$, $(2n^2 - 3n + 2) + (D + 1) = D + 2n^2 - 3(n - 1) \le D + 2n^2$. Because $|\mathbb{K}| \ge D + 2n^2$, there exist $D + 1$ distinct elements $\alpha_0, \alpha_1, \dots, \alpha_D \in \mathbb{K}^\times$ each satisfying $\alpha_j^k \neq 1$ for all $1 \le k \le 2n - 2$.

For each $j \in \{0, \dots, D\}$, Lemma 3.3 gives a $\mathbb{K}$-algebra isomorphism $\Phi_{\alpha_j} : \mathcal{H}_{\alpha_j}(S_n) \xrightarrow{\sim} \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{K})$. Pulling back the $\mathbb{K}$-linear coordinate functional $[T_{\mathrm{id}}] : \mathcal{H}_{\alpha_j}(S_n) \to \mathbb{K}$ along $\Phi_{\alpha_j}^{-1}$ yields unique matrices $C_{\lambda, \alpha_j} \in M_{f^\lambda}(\mathbb{K})$ such that for all $w_1, \dots, w_d \in S_n$,
$$H_{\alpha_j}^d(w_1, \dots, w_d) = [T_{\mathrm{id}}]\big(T_{w_1} \cdots T_{w_d}\big)\Big|_{q = \alpha_j} = \sum_{\lambda \vdash n} \operatorname{Tr}\!\left(C_{\lambda, \alpha_j}\, \rho_{\lambda, \alpha_j}(T_{w_1}) \rho_{\lambda, \alpha_j}(T_{w_2}) \cdots \rho_{\lambda, \alpha_j}(T_{w_d})\right).$$
Absorbing $C_{\lambda, \alpha_j}$ into the first mode ($\tilde{\rho}_1(w_1) := C_{\lambda, \alpha_j} \rho_{\lambda, \alpha_j}(T_{w_1})$) and expanding the matrix trace over $(k_1, \dots, k_d) \in [f^\lambda]^d$ expresses each $\lambda$-term as a sum of $(f^\lambda)^d$ simple tensors over $\mathbb{K}$. Hence
$$\operatorname{rank}_{\mathbb{K}}\big(H_{\alpha_j}^d\big) \le \sum_{\lambda \vdash n} (f^\lambda)^d \qquad (\forall j = 0, \dots, D).$$

By Lemma 3.1(3), for every fixed tuple $(w_1, \dots, w_d) \in S_n^d$, $q \mapsto H_q^d(w_1, \dots, w_d)$ is a polynomial in $\mathbb{K}[q]$ of degree at most $D$ whose value at $q = 1$ is $T_{S_n}^d(w_1, \dots, w_d)$. By Lagrange interpolation at the $D + 1$ distinct points $\alpha_0, \dots, \alpha_D \in \mathbb{K}$, letting $L_j(1) := \prod_{k \neq j} \frac{1 - \alpha_k}{\alpha_j - \alpha_k} \in \mathbb{K}$, we have the exact identity of tensors over $\mathbb{K}$:
$$T_{S_n}^d = H_1^d = \sum_{j=0}^D L_j(1) \cdot H_{\alpha_j}^d.$$
Therefore
$$\operatorname{rank}_{\mathbb{K}}(T_{S_n}^d) \le (D + 1) \sum_{\lambda \vdash n} (f^\lambda)^d \le \left((d-1)\binom{n}{2} + 1\right) (n!)^{d/2},$$
where $\sum_{\lambda \vdash n} (f^\lambda)^d \le (n!)^{d/2}$ follows from $\sum_{\lambda \vdash n} (f^\lambda)^2 = n!$ (so $\max_\lambda f^\lambda \le (n!)^{1/2}$). Applying Lemma 0.2 transfers this bound to $\mathbb{F}_q$ with factor $r^{d-1}$. Finally, Lemma 0.1(1) applied to $A_n \le S_n$ ($|S_n| = 2 |A_n|$) yields the corollary for $A_n$. $\square$

---

## 7. Proof of Theorem 4 (Uniform Polynomial-Exponent Bounds for All Finite Simple Groups and 2-Step Nilpotent $2$-Groups)

### Theorem 4A (All Finite Simple Groups Over Every Field)

For **every** finite simple group $S$ and **every** field $\mathbb{F}$:
1. *(Order $3$)* $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^{2 - \frac{1}{104}} = |S|^{\frac{207}{104}}$.
2. *(Large $d$ — uniform Raz refutation)* $\operatorname{rank}_{\mathbb{F}}(T_S^d) \le |S|^{\left(1 - \frac{1}{250}\right) d}$ for all $d \ge 6$.

*Proof.* First observe that (2) follows immediately from (1) via Lemma 1.3(2): for even $d = 2m \ge 6$, $\operatorname{rank}_{\mathbb{F}}(T_S^d) \le (|S|^{207/104})^{d/2} = |S|^{(1 - 1/208) d} < |S|^{(1 - 1/250) d}$; for odd $d = 2m + 1 \ge 7$,
$$\operatorname{rank}_{\mathbb{F}}(T_S^d) \le |S| \cdot (|S|^{207/104})^{(d-1)/2} = |S|^{\frac{1}{208} + \left(1 - \frac{1}{208}\right) d} \le |S|^{\left(1 - \frac{1}{250}\right) d},$$
because $\frac{1}{208} + \left(1 - \frac{1}{208}\right) d \le \left(1 - \frac{1}{250}\right) d \iff d \ge \frac{250}{42} = \frac{125}{21}$ (which holds for all $d \ge 6$, verified in exact integers at $d = 7$: $1450 \cdot 250 = 362{,}500 < 362{,}544 = 249 \cdot 7 \cdot 208$). Thus it suffices to prove (1) for every finite simple group $S$!

By the Classification of Finite Simple Groups (CFSG), every finite simple group $S$ falls into one of four classes:

1. **Cyclic groups of prime order $S \cong \mathbb{Z}_p$:** By Lemma 1.1, $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^{7/4} < |S|^{207/104}$.
2. **Alternating groups $S = A_n$ ($n \ge 5$):**
   - *Case $n \ge 23$:* By Theorem 3 (Corollary for $A_n$, at $d = 3$, noting $r \le \lceil \log_2(2\binom{n}{2} + 2n^2) \rceil \le \lceil \log_2(5n^2) \rceil$ for every finite field $\mathbb{F}_q$ with $q \ge 2$, and $r = 1$ for infinite fields):
     $$\operatorname{rank}_{\mathbb{F}}(T_{A_n}^3) \le \lceil \log_2(5n^2) \rceil^2 (n^2 - n + 1) 2^{3/2} |A_n|^{3/2}.$$
     We prove by induction on $n \ge 23$ that $F(n) := \lceil \log_2(5n^2) \rceil^2 (n^2 - n + 1) 2^{3/2} \le |A_n|^{1/4}$, i.e., $F(n)^4 \le n!/2$:
     - Base case $n = 23$: $\lceil \log_2(5 \cdot 23^2) \rceil = \lceil \log_2(2645) \rceil = 12$, $23^2 - 23 + 1 = 507$, and $(12^2 \cdot 507)^4 \cdot 64 = 73008^4 \cdot 64 < 23!/2 = |A_{23}|$ (verified in exact integers in `verify.py` Suite 6).
     - Inductive step $n \to n + 1$ ($n \ge 23$): $|A_{n+1}| / |A_n| = n + 1 \ge 24$, while $\lceil \log_2(5(n+1)^2) \rceil \le \lceil \log_2(5n^2) \rceil + 1 \le \frac{13}{12} \lceil \log_2(5n^2) \rceil$ (since $\lceil \log_2(5n^2) \rceil \ge 12$) and $\frac{(n+1)^2 - (n+1) + 1}{n^2 - n + 1} = 1 + \frac{2n}{n^2 - n + 1} \le 1 + \frac{46}{507} < \frac{11}{10}$. Hence $(F(n+1)/F(n))^4 < \big((\frac{13}{12})^2 \cdot \frac{11}{10}\big)^4 = (\frac{1859}{1440})^4 < 24 \le n + 1$ (since $1859^4 < 24 \cdot 1440^4$ in exact integers).
     Therefore $\operatorname{rank}_{\mathbb{F}}(T_{A_n}^3) \le |A_n|^{7/4} < |A_n|^{207/104}$ for all $n \ge 23$.
   - *Case $5 \le n \le 22$:* Every such $A_n$ contains an explicit abelian subgroup $A$ satisfying $|A|^{26} \ge |A_n|$: for $n = 5$, $V_4 = \langle (12)(34), (13)(24) \rangle \le A_5$ has order $4$ ($4^{26} > 60$); for $6 \le n \le 22$, the direct product $C_3^{\lfloor n/3 \rfloor} \le A_n$ generated by $\lfloor n/3 \rfloor$ disjoint $3$-cycles (each an even permutation) is abelian of order $3^{\lfloor n/3 \rfloor}$, and $3^{26 \lfloor n/3 \rfloor} \ge n!/2 = |A_n|$ holds for all $6 \le n \le 22$ (verified in exact integers in `verify.py` Suite 6). By Lemmas 1.1–1.2, $\operatorname{rank}_{\mathbb{F}}(T_{A_n}^3) \le |A_n|^2 / |A|^{1/4} \le |A_n|^{207/104}$.
3. **Finite simple groups of Lie type $S = G(q)$ ($q = \ell^f$, $\ell$ prime) and the Tits group ${}^2 F_4(2)'$:**  
   We show that EVERY such simple group $S$ contains an abelian unipotent subgroup $A \le S$ satisfying $|A| \ge |S|^{1/26}$ (first establishing $|S| < q^{\dim G}$):
   - *Order upper bound $|S| < q^{\dim G}$:* For untwisted Chevalley groups, $|G(q)| = \frac{1}{d_0} q^{|\Phi^+|} \prod_{i=1}^r (q^{d_i} - 1) < q^{|\Phi^+| + \sum d_i} = q^{\dim G}$. For twisted groups, pairing $(q^a + 1)$ factors with smaller $(q^b - 1)$ factors ($b < a$, using $(q^a + 1)(q^b - 1) = q^{a+b} - q^a + q^b - 1 < q^{a+b}$ for all $q \ge 2$):
     - ${}^2 A_r(q) = \mathrm{PSU}_{r+1}(q)$: $|\mathrm{SU}_m(q)| = q^{\binom{m}{2}} \prod_{i=2}^m (q^i - (-1)^i)$; pairing $(q^{2j}-1)(q^{2j+1}+1) < q^{4j+1}$ gives $|S| < q^{m^2 - 1} = q^{r(r+2)}$.
     - ${}^2 D_r(q) = \mathrm{P\Omega}^-_{2r}(q)$ ($r \ge 4$): pairing $(q^2 - 1)(q^r + 1) < q^{r+2}$ gives $|S| < q^{r(2r-1)}$.
     - ${}^2 E_6(q)$: pairing $(q^2-1)(q^5+1) < q^7$ and $(q^6-1)(q^9+1) < q^{15}$ gives $|S| < q^{78}$.
     - ${}^3 D_4(q)$: $(q^2-1)(q^8+q^4+1) = q^{10} - q^8 + q^6 - q^4 + q^2 - 1 < q^{10}$ gives $|S| < q^{28}$.
     - ${}^2 B_2(q)$ ($q = 2^{2m+1} \ge 8$): $(q-1)(q^2+1) < q^3$ gives $|S| < q^5$.
     - ${}^2 G_2(q)$ ($q = 3^{2m+1} \ge 27$): $(q-1)(q^3+1) < q^4$ gives $|S| < q^7$.
     - ${}^2 F_4(q)$ ($q = 2^{2m+1} \ge 2$; Tits group ${}^2 F_4(2)'$ has index $2$): $(q^4-1)(q^6+1) < q^{10}$ and $(q-1)(q^3+1) < q^4$ gives $|S| < q^{26}$.
   - *Explicit abelian unipotent subgroup $A \le S$:*
     - **Classical families:**
       - $A_r(q) = \mathrm{PSL}_{r+1}(q)$ ($\dim = r(r+2)$): block upper-triangular matrices $\begin{pmatrix} I_a & X \\ 0 & I_b \end{pmatrix}$ with $a = \lfloor(r+1)/2\rfloor$, $b = \lceil(r+1)/2\rceil$ form an abelian subgroup of order $q^{ab}$; ratio $ab / (r(r+2)) \ge 1/4$.
       - ${}^2 A_r(q) = \mathrm{PSU}_{r+1}(q)$ ($r \ge 2$, $m = r+1$, $\dim = r(r+2)$): for $m = 2k$, block matrices $\begin{pmatrix} I_k & X \\ 0 & I_k \end{pmatrix}$ with $X + X^\dagger = 0$ over $\mathbb{F}_{q^2}$ form an abelian subgroup of order $q^{k^2}$; for $m = 2k+1$, fixing a nonzero $u_0 \in \mathbb{F}_{q^2}^k$ and taking $\begin{pmatrix} I_k & \lambda u_0 & X \\ 0 & 1 & -\lambda u_0^\dagger \\ 0 & 0 & I_k \end{pmatrix}$ ($\lambda \in \mathbb{F}_q$, $X + X^\dagger + \lambda^2 u_0 u_0^\dagger = 0$) gives an abelian subgroup of order $q^{k^2 + 1}$. Ratio $\ge 5/24 > 1/5$.
       - $B_r(q), C_r(q)$ ($r \ge 2$, $\dim = r(2r+1)$): for $C_r(q) = \mathrm{PSp}_{2r}(q)$ (and $B_r(2^f) \cong C_r(2^f)$), the Siegel unipotent radical (symmetric $r \times r$ matrices) is abelian of order $q^{\binom{r+1}{2}}$ (ratio $\ge 1/4$); for $B_r(q) = \Omega_{2r+1}(q)$ in odd characteristic, a maximal totally isotropic $r$-space $W$ has unipotent-radical center $\Lambda^2(W)$ of order $q^{\binom{r}{2}}$ plus a 1-dimensional line in $W \otimes (W^\perp/W)$, giving an abelian subgroup of order $q^{\binom{r}{2}+1}$ (ratio $\frac{r(r-1)/2 + 1}{r(2r+1)} \ge \frac{4}{21} > \frac{1}{6} > \frac{1}{26}$ for all $r \ge 2$).
       - $D_r(q), {}^2 D_r(q)$ ($r \ge 4$, $\dim = r(2r-1)$): for $D_r(q) = \mathrm{P\Omega}^+_{2r}(q)$, a maximal totally isotropic $r$-space $W$ has unipotent-radical center $\Lambda^2(W)$ of order $q^{\binom{r}{2}}$ (ratio $\frac{r-1}{2(2r-1)} \ge \frac{3}{14}$); for ${}^2 D_r(q) = \mathrm{P\Omega}^-_{2r}(q)$, a maximal totally isotropic $(r-1)$-space $W$ has unipotent-radical center $\Lambda^2(W)$ of order $q^{\binom{r-1}{2}}$ (ratio $\frac{(r-1)(r-2)}{2r(2r-1)} \ge \frac{3}{28} > \frac{1}{10} > \frac{1}{26}$ for all $r \ge 4$).
     - **Exceptional & Steinberg twisted families ($G_2, F_4, E_6, E_7, E_8, {}^2 E_6, {}^3 D_4$):**  
       In any irreducible reduced root system $\Phi$, if $\alpha, \beta \in \Phi^+$ satisfy $\alpha + \beta \notin \Phi^+$, then $\langle \alpha, \beta \rangle \ge 0$, so for any positive integers $i, j \ge 1$ with $(i, j) \neq (1, 1)$ we have $\|i\alpha + j\beta\|^2 \ge (i^2 + j^2)\min_{\gamma \in \Phi}\|\gamma\|^2 \ge 5 \min_{\gamma \in \Phi}\|\gamma\|^2 > 3 \min_{\gamma \in \Phi}\|\gamma\|^2 \ge \max_{\gamma \in \Phi}\|\gamma\|^2$, whence $i\alpha + j\beta \notin \Phi^+$. Therefore, by Chevalley's commutator formula $[U_\alpha, U_\beta] \subseteq \prod_{i,j \ge 1} U_{i\alpha + j\beta} = \{1\}$, any sum-free subset $\Sigma \subseteq \Phi^+$ generates an abelian unipotent subgroup $\prod_{\alpha \in \Sigma} U_\alpha$ of order $q^{|\Sigma|}$ (and for ${}^2 E_6, {}^3 D_4$, any graph-automorphism-invariant sum-free subset $\Sigma \subseteq \Phi^+$ gives an abelian subgroup of order $q^{|\Sigma|}$). Exact branch-and-bound over $\Phi^+$ (verified in `verify.py` Suite 6) gives explicit sum-free subsets of sizes:
       $$(G_2, F_4, E_6, E_7, E_8, {}^2 E_6, {}^3 D_4) \;:\; (3/14,\; 9/52,\; 16/78,\; 27/133,\; 36/248,\; 12/78,\; 5/28),$$
       all $\ge 36/248 = 9/62 > 1/26$.
     - **Suzuki & Ree families (${}^2 B_2(q), {}^2 G_2(q), {}^2 F_4(q)$) and Tits group ${}^2 F_4(2)'$:**  
       For ${}^2 B_2(q)$ ($q \ge 8$), ${}^2 G_2(q)$ ($q \ge 27$), and ${}^2 F_4(q)$ ($q \ge 8$), the center $Z(U)$ of a Sylow subgroup $U$ is elementary abelian of order $q$, giving ratio $\ge 1/5, 1/7, 1/26$ respectively. For the Tits group $S = {}^2 F_4(2)'$ of order $17{,}971{,}200$ (index $2$ in ${}^2 F_4(2)$), any nontrivial abelian subgroup $A$ (even of order $2$) already satisfies $2^{26} = 67{,}108{,}864 > 17{,}971{,}200 = |S|$ (moreover, intersecting Vdovin's order-$32$ abelian subgroup of ${}^2 F_4(2)$ with the index-$2$ subgroup ${}^2 F_4(2)'$ gives an abelian subgroup of order $\ge 16$, which also satisfies $16^{62} > 17{,}971{,}200^9$).

   Applying Lemmas 1.1–1.2 to $A \le S$ yields $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^2 / |A|^{1/4} \le |S|^{207/104}$.
4. **All 26 sporadic simple groups:**  
   By the Sylow–Miller argument proved in Lemma 1.4, if a prime power $p^e$ divides $|S|$, then a Sylow $p$-subgroup $P \le S$ contains an abelian normal subgroup $A$ of order $p^a$ where $a + a^2 \ge e$. Checking the exact prime factorizations of all 26 sporadic simple groups (from the ATLAS of Finite Groups, verified in exact integer arithmetic in `verify.py` Suite 6 — including the two largest, the Baby Monster $B$ where $3^{13} \mid |B| \implies a \ge 4 \implies |A| \ge 81$ with $81^{26} > |B|$, and the Monster $M$ where $13^3 \mid |M| \implies a \ge 2 \implies |A| \ge 169$ with $169^{26} > |M|$) proves $|A|^{26} \ge |S|$ for every one of the 26 sporadic groups. By Lemmas 1.1–1.2, $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^2 / |A|^{1/4} \le |S|^{207/104}$.

This proves (1) and hence (2) for every finite simple group $S$ and every field $\mathbb{F}$. $\square$

### Theorem 4B (All 2-Step Nilpotent Elementary-$2$ Groups Over $\mathbb{F}_2$)

Let $P$ be any finite 2-group sitting in a central extension $1 \to \mathbb{F}_2^r \to P \to \mathbb{F}_2^k \to 1$ ($|P| = 2^{k+r}$, $k, r \ge 1$) with bilinear 2-cocycle $\omega : \mathbb{F}_2^k \times \mathbb{F}_2^k \to \mathbb{F}_2^r$ (i.e., $(a_1, b_1)(a_2, b_2) = (a_1 + a_2 + \omega(b_1, b_2),\, b_1 + b_2)$). Then over $\mathbb{F}_2$:
$$\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le O(k^3 r^3) \cdot |P|^{11/6}.$$

*Proof.* We balance two upper bounds on $\operatorname{rank}_{\mathbb{F}_2}(T_P^3)$:
1. *(Coset reduction on the central subgroup $Z = \mathbb{F}_2^r \trianglelefteq P$):* Note that $T_{\mathbb{F}_2^m}^3$ has $\mathbb{F}_2$-rank at most $O(m^3 \cdot 2^m)$: indeed, $\mathbb{F}_2[\mathbb{F}_2^m] \cong \mathbb{F}_2[y_1, \dots, y_m]/(y_1^2, \dots, y_m^2)$ ($y_i = e_i - 1$); mapping each subset monomial $\prod_{i \in S} y_i \mapsto t^{\sum_{i \in S} 2^{i-1}} u^{|S|}$ reduces multiplication to bivariate polynomial multiplication of $t$-degree $< 2^{m+1}$ and $u$-degree $\le 2m$ (since $\operatorname{popcount}(a + b) = \operatorname{popcount}(a) + \operatorname{popcount}(b)$ iff $a$ and $b$ have disjoint binary supports), which by evaluation-interpolation over $\mathbb{F}_{2^{\lceil \log_2(2^{m+1}) \rceil}}$ and Lemma 0.2 has $\mathbb{F}_2$-rank $O(m^3 \cdot 2^m)$. By Lemma 1.2 with $H = Z$,
   $$\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le 2^{2k} \cdot O(r^3 \cdot 2^r) = O(r^3) \cdot 2^{2k + r}.$$
2. *(Multilinear low-degree cocycle decomposition):* In $P$, $(a_1, b_1)(a_2, b_2)(a_3, b_3) = (0, 0)$ iff $b_1 + b_2 + b_3 = 0$ and $a_1 + a_2 + a_3 + \omega(b_1, b_2) + \omega(b_1 + b_2, b_3) = 0$. Since $b_1 + b_2 = b_3$ when $b_1 + b_2 + b_3 = 0$, the change of coordinates $\tilde{a}_3 := a_3 + \omega(b_3, b_3)$ on the third mode (a bijection on $P$, preserving rank) gives
   $$T_P^3\big((a_1, b_1), (a_2, b_2), (a_3, b_3)\big) = \sum_{c \in \mathbb{F}_2^r} \llbracket a_1 + a_2 + \tilde{a}_3 = c \rrbracket \cdot T_{\mathbb{F}_2^k}^3(b_1, b_2, b_3) \cdot \llbracket \omega(b_1, b_2) = c \rrbracket.$$
   For each fixed $c \in \mathbb{F}_2^r$:
   - $\llbracket a_1 + a_2 + \tilde{a}_3 = c \rrbracket$ is a shift of $T_{\mathbb{F}_2^r}^3$, hence has $\mathbb{F}_2$-rank $O(r^3 \cdot 2^r)$;
   - $T_{\mathbb{F}_2^k}^3(b_1, b_2, b_3)$ has $\mathbb{F}_2$-rank $O(k^3 \cdot 2^k)$;
   - $\llbracket \omega(b_1, b_2) = c \rrbracket = \prod_{t=1}^r (1 + c_t + \omega_t(b_1, b_2))$ is a polynomial in $(b_1, b_2) \in \mathbb{F}_2^k \times \mathbb{F}_2^k$ of degree at most $r$ in $b_1$, hence as a $2^k \times 2^k$ matrix over $\mathbb{F}_2$ its columns lie in the space of multilinear polynomials in $b_1$ of degree $\le r$, which has dimension $\sum_{j=0}^r \binom{k}{j} =: \binom{k}{\le r}$. Thus $\operatorname{rank}_{\mathbb{F}_2}\big(\llbracket \omega(b_1, b_2) = c \rrbracket\big) \le \binom{k}{\le r}$.

   Summing over all $2^r$ values of $c$ and taking Hadamard products of simple tensors gives
   $$\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le O(r^3 k^3) \cdot 2^{2r + k} \binom{k}{\le r}.$$

Now set $\alpha := r / k$. If $\alpha \ge 1/5$, Bound (1) gives
$$2^{2k + r} = |P|^{(2 + \alpha)/(1 + \alpha)} \le |P|^{11/6}.$$
If $0 < \alpha < 1/5$ (so $r < k/5$), evaluating $(1 + 1/4)^k = \sum_{j=0}^k \binom{k}{j} 4^{-j} \ge 4^{-r} \binom{k}{\le r} > 4^{-k/5} \binom{k}{\le r}$ yields
$$\binom{k}{\le r} < 4^{k/5} \left(\frac{5}{4}\right)^k = \left(\frac{3125}{256}\right)^{k/5} < 2^{\frac{3}{4} k},$$
where the final inequality holds in exact integer arithmetic since $3125^4 = 95{,}367{,}431{,}640{,}625 < 140{,}737{,}488{,}355{,}328 = 2^{15} \cdot 256^4$. Therefore Bound (2) gives
$$2^{2r + k} \binom{k}{\le r} < 2^{(7/4 + 2\alpha) k} = |P|^{\frac{7/4 + 2\alpha}{1 + \alpha}} = |P|^{2 - \frac{1/4}{1 + \alpha}} < |P|^{43/24} < |P|^{11/6}.$$
In both regimes, $\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le O(k^3 r^3) |P|^{11/6}$. $\square$

---

## 8. Computational Verification (`verify.py`)

The companion script `verify.py` uses **zero floating-point arithmetic** (pure integer, `fractions.Fraction`, `sympy` exact rational/polynomial, and lookup-table $\mathbb{F}_{p^r}$ arithmetic) and verifies:
- **Suite 1:** Universal symbolic verification over $\mathbb{Z}(\alpha, x, y)$ of the quadratic, braid, and Jucys–Murphy identities for Young's seminormal representation across all $2\times 2$, $3\times 3$ (all four row/column subcases), and $6\times 6$ generic orbits (proving Lemma 3.2 and Lemma 3.3 Step 1 for all $n \ge 2$, all $\lambda \vdash n$, and all fields simultaneously).
- **Suite 2:** Exact finite-field verification of the isomorphism $\Phi_\alpha : \mathcal{H}_\alpha(S_n) \xrightarrow{\sim} \bigoplus_{\lambda \vdash n} M_{f^\lambda}(\mathbb{F}_{q^r})$ for $S_3, S_4, S_5$ over $\mathbb{F}_{16}, \mathbb{F}_{32}, \mathbb{F}_{27}$, AND full end-to-end exact Lagrange interpolation at $\alpha = 1$ recovering **every** entry of $T_{S_3}^3$ ($216$), $T_{S_3}^4$ ($1{,}296$), $T_{S_4}^3$ ($13{,}824$), and the subtensor $T_{A_4}^3$ ($1{,}728$) over $\mathbb{F}_2$.
- **Suite 3:** Coprime Wedderburn–Artin decomposition $\mathbb{F}_2[\mathbb{Z}_7 \rtimes \mathbb{Z}_3] \cong \mathbb{F}_2[\mathbb{Z}_3] \oplus M_3(\mathbb{F}_2) \oplus M_3(\mathbb{F}_2)$ via explicit central orthogonal idempotents.
- **Suite 4:** Exact non-normal subgroup coset identity (Lemma 1.2) over $\mathbb{Z}$ (hence over every field) across 9 non-abelian group/subgroup pairs ($S_4/S_3$, $S_4/C_4$, $A_4/C_3$, $A_5/V_4$, $A_5/C_5$ [all $216{,}000$ triples], $D_4/C_2$, $Q_8/C_4$, $\mathrm{SL}_2(\mathbb{F}_3)/C_3$, $\mathrm{SL}_2(\mathbb{F}_3)/C_4$), plus exact pairwise contraction $T_G^4$ from explicit rank-$R$ $\mathbb{F}_2$-decompositions of $T_G^3$ (Lemma 1.3(2)) on $S_3$ ($1{,}296$), $D_4$ ($4{,}096$), and $Q_8$ ($4{,}096$).
- **Suite 5:** Exact $\mathbb{Z}$-symbolic verification of the 6-multiplication degree-2 identity and integer checks $M(n)^4 \le n^7$ ($n = 1..200$) and the exact rational inequalities of Lemma 1.1.
- **Suite 6:** Exact root-system generation and sum-free subset search for $G_2, F_4, E_6, E_7, E_8, {}^2 E_6, {}^3 D_4$ plus exact `Fraction` ratio checks across all 16 Lie-type families and the Tits group ${}^2 F_4(2)'$.

Re-run verification command:
```bash
.venv/bin/python targets/alexeev-1102.0072-nonabelian-grouptensor/verify.py
```
