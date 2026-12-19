# Settlement: Latvian QFAs (LaQFAs) Recognize Every Stochastic Language with a Cutpoint

**Target:** `ambainis-1507.01988-laqfa-cutpoint`
**Primary source:** Andris Ambainis and Abuzer Yakaryılmaz, *"Automata and Quantum Computing"*, `arXiv:1507.01988v2 [cs.FL]` (v1 July 7, 2015; v2 July 4, 2018), Section 4.4, `Automata_and_Quantum_Computing-v28.tex` line 822 (published in *Handbook of Automata Theory*, Vol. II, Ch. 17, EMS Press, 2021, `DOI:10.4171/automata-2/17`).

**Question (`Automata_and_Quantum_Computing-v28.tex` line 822):**
> *"For LaQFAs, it is still an open problem whether they can recognize every stochastic language with a cutpoint."*

**Answer:** **YES.** Every stochastic language $L \in \mathsf{S}$ (and likewise every $L \in \mathsf{coS}$, $\mathsf{S}^{\neq}$, and $\mathsf{S}^=$) is recognized by a Latvian quantum finite automaton (LaQFA) with a prime number of states $p \ge k + 2$ (where $k$ is the state count of a 1PFA recognizing $L$), initial state $|q_1\rangle$, single accepting state $Q_a = \{q_1\}$, one unitary $U_\sigma \in U(p)$ followed by the standard-basis projective measurement $M_{\mathrm{std}} = \{|q_1\rangle\langle q_1|, \dots, |q_p\rangle\langle q_p|\}$ on each symbol $\sigma \in \tilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$, and rational cutpoint $1/p$. Moreover, when the 1PFA transitions and cutpoint are algebraic (in particular rational), the unitaries $U_\sigma$ can be chosen with algebraic entries (so the answer remains **YES** over algebraic amplitudes $\mathbb{A}$ as well as $\mathbb{C}$).

---

## Main Theorem

**Theorem.** Let $\mathcal{P} = (Q_{\mathcal{P}}, \Sigma, \{A_\sigma \mid \sigma \in \tilde{\Sigma}\}, q_1, Q_a^{\mathcal{P}})$ be any $k$-state 1PFA ($k \ge 1$, real column-stochastic matrices $A_\sigma \in \mathbb{R}^{k \times k}$, endmarkers $\cent, \dollar$, $\tilde{w} = \cent w \dollar$) and let $\lambda \in \mathbb{R}$. Choose any odd prime $p \ge k + 2$. Then there exist real numbers $\alpha, \beta > 0$ and a $p$-state LaQFA $\mathcal{M}$ over $\Sigma$ with state set $Q = \{q_0, \dots, q_{p-1}\}$ (identifying $q_0$ with the initial state and accepting set $Q_a = \{q_0\}$), where each symbol $\sigma \in \tilde{\Sigma}$ applies a single unitary $U_\sigma \in U(p)$ followed by the canonical-basis projective measurement $M_{\mathrm{std}} = \{|q_j\rangle\langle q_j| : j \in \mathbb{Z}_p\}$ (independent of measurement outcomes), such that for every $w \in \Sigma^*$,
$$f_{\mathcal{M}}(w) = \frac{1}{p} + \beta \alpha^{|w|+1} \bigl(f_{\mathcal{P}}(w) - \lambda\bigr).$$
In particular, $\mathcal{M}$ recognizes $\{w \in \Sigma^* \mid f_{\mathcal{P}}(w) > \lambda\}$ with strict cutpoint $1/p$, $\{w \in \Sigma^* \mid f_{\mathcal{P}}(w) \ge \lambda\}$ with nonstrict cutpoint $1/p$, and $\{w \in \Sigma^* \mid f_{\mathcal{P}}(w) \neq \lambda\}$ with exclusive cutpoint $1/p$. Thus the class of languages recognized by LaQFAs with strict cutpoint equals $\mathsf{S}$ (and with unbounded error equals $\mathsf{uS} = \mathsf{S} \cup \mathsf{coS}$, since every LaQFA is a special case of a 1QFA).

*(Remark on the no-$\cent$ convention: if $\mathcal{P}$ has no left endmarker $\cent$, take $A_\cent = I_k$ in the construction below when $\mathcal{M}$ uses $\cent$. Even if $\mathcal{M}$ itself also omits $\cent$ while keeping $\dollar$, choosing prime $p \ge k + 3$ and setting $\hat{v} = (v^T, -\mathbf{1}_k^T v, 0_{p-k-3}^T, 0, 0)^T$ yields $\hat{v}^T \mathbf{1}_p = 0$ and $f_{\mathcal{M}}(w) = \frac{1}{p} + \beta \alpha^{|w|}(f_{\mathcal{P}}(w) - \lambda)$ for all $w \in \Sigma^*$, including $w = \varepsilon$.)*

---

## Proof

We index rows and columns of $p \times p$ matrices by $\mathbb{Z}_p = \{0, 1, \dots, p-1\}$ and write $e_0, \dots, e_{p-1}$ for the standard basis of $\mathbb{R}^p$ (and $|q_0\rangle, \dots, |q_{p-1}\rangle$ for the corresponding orthonormal basis of $\mathbb{C}^p$). Let $\mathbf{1}_m \in \mathbb{R}^m$ be the all-ones vector and $J_p = \mathbf{1}_p \mathbf{1}_p^T \in \mathbb{R}^{p \times p}$ the all-ones matrix. Define the affine subspace of matrices with all row and column sums equal to $1$,
$$\mathcal{A}_p = \{M \in \mathbb{R}^{p \times p} \mid M \mathbf{1}_p = \mathbf{1}_p \text{ and } \mathbf{1}_p^T M = \mathbf{1}_p^T\},$$
and its tangent space (zero row and column sums),
$$T_0 \mathcal{A}_p = \{Z \in \mathbb{R}^{p \times p} \mid Z \mathbf{1}_p = 0 \text{ and } \mathbf{1}_p^T Z = 0\}.$$
Notice $\dim_{\mathbb{R}} T_0 \mathcal{A}_p = (p - 1)^2$.

A matrix $D \in \mathbb{R}^{p \times p}$ is *unistochastic* if there exists a unitary $U \in U(p)$ such that $D_{jk} = |U_{jk}|^2$ for all $j, k \in \mathbb{Z}_p$. Write $\Phi : U(p) \to \mathcal{A}_p$ for the smooth map $\Phi(U)_{jk} = |U_{jk}|^2$ (every unitary has unit-norm rows and columns, so $\Phi(U) \in \mathcal{A}_p$ and every entry of $\Phi(U)$ is nonnegative, i.e., $\Phi(U)$ is doubly stochastic).

### Lemma 1 (Zero-sum multiplicative embedding)

Let $p \ge 3$ and $s = p - 2 \ge 1$. Define $\iota : \mathbb{R}^{s \times s} \to \mathbb{R}^{p \times p}$ in block form with block sizes $(s, 1, 1)$ by
$$\iota(B) = \begin{pmatrix} B & 0 & -B \mathbf{1}_s \\ -\mathbf{1}_s^T B & 0 & \mathbf{1}_s^T B \mathbf{1}_s \\ 0 & 0 & 0 \end{pmatrix}.$$
Then for all $B, B_1, B_2 \in \mathbb{R}^{s \times s}$:
1. $\iota(B) \in T_0 \mathcal{A}_p$ (so $\iota(B) J_p = J_p \iota(B) = 0$).
2. $\iota(B_1)\iota(B_2) = \iota(B_1 B_2)$.

*Proof.*
1. Multiplying on the right by $\mathbf{1}_p = (\mathbf{1}_s^T, 1, 1)^T$ gives $(B\mathbf{1}_s - B\mathbf{1}_s, \; -\mathbf{1}_s^T B\mathbf{1}_s + \mathbf{1}_s^T B\mathbf{1}_s, \; 0)^T = 0$. Multiplying on the left by $\mathbf{1}_p^T = (\mathbf{1}_s^T, 1, 1)$ gives $(\mathbf{1}_s^T B - \mathbf{1}_s^T B, \; 0, \; -\mathbf{1}_s^T B\mathbf{1}_s + \mathbf{1}_s^T B\mathbf{1}_s) = 0$. Since $J_p = \mathbf{1}_p \mathbf{1}_p^T$, both $\iota(B) J_p = (\iota(B)\mathbf{1}_p)\mathbf{1}_p^T = 0$ and $J_p \iota(B) = \mathbf{1}_p(\mathbf{1}_p^T \iota(B)) = 0$ follow immediately.
2. In the block product $\iota(B_1)\iota(B_2)$, the middle column of $\iota(B_1)$ and the bottom row of $\iota(B_2)$ are identically zero, so:
   - block $(1,1)$ is $B_1 B_2$;
   - block $(1,3)$ is $-B_1 B_2 \mathbf{1}_s$;
   - block $(2,1)$ is $-\mathbf{1}_s^T B_1 B_2$;
   - block $(2,3)$ is $\mathbf{1}_s^T B_1 B_2 \mathbf{1}_s$;
   - column $2$ and row $3$ are identically zero.
   This equals $\iota(B_1 B_2)$. $\square$

### Lemma 2 (Open unistochastic neighborhood of the flat matrix $\frac{1}{p} J_p$)

Let $p$ be any odd prime. There exists $\varepsilon = \varepsilon(p) > 0$ such that every $M = \frac{1}{p} J_p + Z$ with $Z \in T_0 \mathcal{A}_p$ and $\|Z\|_\infty < \varepsilon$ is unistochastic (i.e., $M = \Phi(U)$ for some $U \in U(p)$).

*Proof.* Let $\omega = e^{2\pi i / p}$ and let $F \in U(p)$ be the discrete Fourier transform matrix $F_{jk} = p^{-1/2} \omega^{jk}$ ($j, k \in \mathbb{Z}_p$). Since $\frac{1}{p} \sum_{k \in \mathbb{Z}_p} \omega^{(j - j')k} = \delta_{j, j'}$, $F$ is unitary and $\Phi(F) = \frac{1}{p} J_p$.

Let $\mathcal{H}_p = \{X \in \mathbb{C}^{p \times p} \mid X^\dagger = X\}$ be the real vector space of $p \times p$ Hermitian matrices. For any $X \in \mathcal{H}_p$, the curve $t \mapsto e^{itX} F$ lies in $U(p)$ (since $(e^{itX})^\dagger e^{itX} = I_p$) and passes through $F$ at $t = 0$. Differentiating $\Phi(e^{itX} F)_{jk} = (e^{itX} F)_{jk} \overline{(e^{itX} F)_{jk}}$ at $t = 0$ gives
$$d\Phi_F(iXF)_{jk} = (iXF)_{jk}\overline{F_{jk}} + F_{jk}\overline{(iXF)_{jk}} = i\Bigl((XF)_{jk}\overline{F_{jk}} - \overline{(XF)_{jk}\overline{F_{jk}}}\Bigr).$$
Substituting $F_{\ell k} \overline{F_{jk}} = p^{-1} \omega^{(\ell - j)k}$ and writing $r = \ell - j \in \mathbb{Z}_p$,
$$(XF)_{jk}\overline{F_{jk}} = \frac{1}{p}\sum_{\ell \in \mathbb{Z}_p} X_{j,\ell}\omega^{(\ell - j)k} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} X_{j, j+r}\omega^{rk}.$$
Taking the complex conjugate, substituting $r \mapsto -r$, and using Hermiticity $\overline{X_{j, j-r}} = X_{j-r, j}$,
$$\overline{(XF)_{jk}\overline{F_{jk}}} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} \overline{X_{j, j-r}}\omega^{rk} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} X_{j-r, j}\omega^{rk}.$$
Hence
$$d\Phi_F(iXF)_{jk} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} i\bigl(X_{j, j+r} - X_{j-r, j}\bigr)\omega^{rk}.$$

We now construct an explicit $\mathbb{R}$-linear right inverse $Z \mapsto X(Z)$ from $T_0 \mathcal{A}_p$ to $\mathcal{H}_p$ such that $d\Phi_F(i X(Z) F) = Z$. Given $Z \in T_0 \mathcal{A}_p$, let $\widehat{Z}_{j,r} = \sum_{k \in \mathbb{Z}_p} Z_{jk}\omega^{-rk}$ be its row-wise DFT, so $Z_{jk} = \frac{1}{p}\sum_{r \in \mathbb{Z}_p} \widehat{Z}_{j,r}\omega^{rk}$. The conditions on $Z$ translate to:
- (a) $\widehat{Z}_{j, 0} = \sum_{k \in \mathbb{Z}_p} Z_{jk} = 0$ for all $j \in \mathbb{Z}_p$ (zero row sums);
- (b) $\sum_{j \in \mathbb{Z}_p} \widehat{Z}_{j, r} = \sum_{k \in \mathbb{Z}_p} \omega^{-rk} \sum_{j \in \mathbb{Z}_p} Z_{jk} = 0$ for all $r \in \mathbb{Z}_p$ (zero column sums);
- (c) $\overline{\widehat{Z}_{j, r}} = \widehat{Z}_{j, -r}$ for all $j, r \in \mathbb{Z}_p$ (reality of $Z$).

It suffices to define $X = X(Z) \in \mathcal{H}_p$ satisfying
$$X_{j, j+r} - X_{j-r, j} = -i \widehat{Z}_{j, r} \qquad \text{for all } j, r \in \mathbb{Z}_p, \tag{$\star$}$$
because multiplying by $i$ gives $i(X_{j, j+r} - X_{j-r, j}) = \widehat{Z}_{j, r}$, whose inverse DFT in $r$ is $Z_{jk}$.

Since $p$ is an odd prime, $\mathbb{Z}_p \setminus \{0\}$ partitions into disjoint sets $R \sqcup (-R)$ where $R = \{1, 2, \dots, (p-1)/2\}$. Define $X$ as follows (with all index arithmetic modulo $p$):
- For every $j \in \mathbb{Z}_p$, set $X_{j, j} = 0$.
- For every $r \in R$, since $p$ is prime and $r \not\equiv 0 \pmod p$, the map $t \mapsto tr \pmod p$ is a bijection $\mathbb{Z}_p \to \mathbb{Z}_p$. For each $t \in \{0, 1, \dots, p-1\}$, set
  $$X_{tr, (t+1)r} = -i \sum_{u=1}^{t} \widehat{Z}_{ur, r}$$
  (with the empty sum at $t = 0$ equal to $0$), and set
  $$X_{(t+1)r, tr} = \overline{X_{tr, (t+1)r}}.$$

Every ordered off-diagonal pair $(a, b) \in \mathbb{Z}_p^2$ ($a \neq b$) has $b - a \in R \sqcup (-R)$ uniquely: if $b - a = r \in R$, the first formula uniquely assigns $X_{a,b}$ (via the unique $t \in \{0, \dots, p-1\}$ with $tr \equiv a$); if $b - a = -r$ with $r \in R$, then $a - b = r \in R$ and the second formula uniquely assigns $X_{a,b} = \overline{X_{b,a}}$. Thus $X$ is well-defined, Hermitian ($X^\dagger = X$), and manifestly $\mathbb{R}$-linear in $Z$.

We verify $(\star)$ for all $j, r \in \mathbb{Z}_p$:
- **Case $r = 0$:** $X_{j,j} - X_{j,j} = 0 = -i\widehat{Z}_{j,0}$ by (a).
- **Case $r \in R$:** Write $j \equiv tr \pmod p$ with $t \in \{0, \dots, p-1\}$.
  - If $1 \le t \le p - 1$: $X_{tr,(t+1)r} - X_{(t-1)r,tr} = -i\sum_{u=1}^{t}\widehat{Z}_{ur,r} + i\sum_{u=1}^{t-1}\widehat{Z}_{ur,r} = -i\widehat{Z}_{tr,r}$.
  - If $t = 0$: $X_{0,r} - X_{(p-1)r,0} = 0 - \bigl(-i\sum_{u=1}^{p-1}\widehat{Z}_{ur,r}\bigr) = i\sum_{u=1}^{p-1}\widehat{Z}_{ur,r} = -i\widehat{Z}_{0,r}$, since $\sum_{u=0}^{p-1}\widehat{Z}_{ur,r} = \sum_{j \in \mathbb{Z}_p}\widehat{Z}_{j,r} = 0$ by (b).
- **Case $r = -r'$ with $r' \in R$:** Using Hermiticity and the case $r' \in R$,
  $$X_{j, j-r'} - X_{j+r', j} = \overline{X_{j-r', j}} - \overline{X_{j, j+r'}} = -\overline{\bigl(X_{j, j+r'} - X_{j-r', j}\bigr)} = -\overline{(-i\widehat{Z}_{j, r'})} = -i\overline{\widehat{Z}_{j, r'}} = -i\widehat{Z}_{j, -r'}$$
  by (c) (noting $-\overline{(-i)} = -i$).

Thus $(\star)$ holds for all $j, r \in \mathbb{Z}_p$, so $d\Phi_F(i X(Z) F) = Z$ for every $Z \in T_0 \mathcal{A}_p$.

Now define the smooth map $\Psi : T_0 \mathcal{A}_p \to T_0 \mathcal{A}_p$ by
$$\Psi(Z) = \Phi\bigl(e^{i X(Z)} F\bigr) - \frac{1}{p} J_p.$$
We have $\Psi(0) = \Phi(F) - \frac{1}{p} J_p = 0$, and for every $Z \in T_0 \mathcal{A}_p$,
$$d\Psi_0(Z) = \left.\frac{d}{dt}\right|_{t=0} \Phi\bigl(e^{it X(Z)} F\bigr) = d\Phi_F\bigl(i X(Z) F\bigr) = Z,$$
so $d\Psi_0 = \mathrm{id}_{T_0 \mathcal{A}_p}$. By the Inverse Function Theorem on the finite-dimensional real vector space $T_0 \mathcal{A}_p \cong \mathbb{R}^{(p-1)^2}$, the image of $\Psi$ contains an open neighborhood of $0$ in $T_0 \mathcal{A}_p$. Hence there exists $\varepsilon > 0$ such that every $Z \in T_0 \mathcal{A}_p$ with $\|Z\|_\infty < \varepsilon$ satisfies $Z = \Psi(Z')$ for some $Z' \in T_0 \mathcal{A}_p$, i.e., $\frac{1}{p} J_p + Z = \Phi(U)$ for the unitary $U = e^{i X(Z')} F \in U(p)$. $\square$

### Proof of the Main Theorem

Given $\mathcal{P} = (Q_{\mathcal{P}}, \Sigma, \{A_\sigma \mid \sigma \in \tilde{\Sigma}\}, q_0, Q_a^{\mathcal{P}})$ (re-indexing $Q_{\mathcal{P}}$ as $\{q_0, \dots, q_{k-1}\}$ with initial state $q_0$), a cutpoint $\lambda \in \mathbb{R}$, and an odd prime $p \ge k + 2$, set $s = p - 2 \ge k$.

1. **Padding:** For each $\sigma \in \tilde{\Sigma}$, form $A'_\sigma \in \mathbb{R}^{s \times s}$ by padding $A_\sigma$ with zeros in rows and columns $k, \dots, s - 1$: $A'_\sigma = \begin{pmatrix} A_\sigma & 0 \\ 0 & 0 \end{pmatrix}$. Clearly $A'_{\sigma_t} \cdots A'_{\sigma_1} = \begin{pmatrix} A_{\sigma_t} \cdots A_{\sigma_1} & 0 \\ 0 & 0 \end{pmatrix}$ for any nonempty sequence of symbols.

2. **Cutpoint-centered readout vector:** Let $\chi \in \mathbb{R}^k$ be the indicator vector of $Q_a^{\mathcal{P}}$ and let $v = \chi - \lambda \mathbf{1}_k \in \mathbb{R}^k$. Set $c = \mathbf{1}_k^T v \in \mathbb{R}$, and define
   $$\hat{v} = \begin{pmatrix} v \\ 0_{p-k} \end{pmatrix} - \frac{c}{p} \mathbf{1}_p \in \mathbb{R}^p.$$
   Then $\hat{v}^T \mathbf{1}_p = \mathbf{1}_k^T v - \frac{c}{p} \cdot p = 0$. Moreover, for any $w \in \Sigma^*$ with $\tilde{w} = \cent w \dollar$, writing $A_{\tilde{w}} = A_\dollar A_{w_{|w|}} \cdots A_{w_1} A_\cent$, column-stochasticity of every $A_\sigma$ implies $\mathbf{1}_k^T A_{\tilde{w}} e_0 = 1$, and by Lemma 1.1 ($\mathbf{1}_p^T \iota(A'_{\tilde{w}}) = 0$):
   $$\hat{v}^T \iota(A'_{\tilde{w}}) e_0 = \begin{pmatrix} v^T & 0_{p-k}^T \end{pmatrix} \iota(A'_{\tilde{w}}) e_0 - 0 = v^T A_{\tilde{w}} e_0 = \chi^T A_{\tilde{w}} e_0 - \lambda \mathbf{1}_k^T A_{\tilde{w}} e_0 = f_{\mathcal{P}}(w) - \lambda.$$

3. **Unistochastic transition matrices:** Let $\varepsilon = \varepsilon(p) > 0$ be given by Lemma 2.
   - Choose $\alpha > 0$ small enough that $\|\alpha \iota(A'_\sigma)\|_\infty < \varepsilon$ for every $\sigma \in \Sigma \cup \{\cent\}$. For each $\sigma \in \Sigma \cup \{\cent\}$, set
     $$D_\sigma = \alpha \iota(A'_\sigma) + \frac{1}{p} J_p.$$
     Since $\iota(A'_\sigma) \in T_0 \mathcal{A}_p$ (Lemma 1.1) and $\|\alpha \iota(A'_\sigma)\|_\infty < \varepsilon$, Lemma 2 gives a unitary $U_\sigma \in U(p)$ with $\Phi(U_\sigma) = D_\sigma$.
   - Set $Z_\dollar = (e_0 - e_1) \hat{v}^T \iota(A'_\dollar) \in \mathbb{R}^{p \times p}$ (valid since $p \ge k + 2 \ge 3$). We have $Z_\dollar \in T_0 \mathcal{A}_p$ because $Z_\dollar \mathbf{1}_p = (e_0 - e_1)\hat{v}^T(\iota(A'_\dollar)\mathbf{1}_p) = 0$ and $\mathbf{1}_p^T Z_\dollar = (\mathbf{1}_p^T(e_0 - e_1))\hat{v}^T\iota(A'_\dollar) = 0$. Choose $\beta > 0$ small enough that $\|\beta Z_\dollar\|_\infty < \varepsilon$, and set
     $$D_\dollar = \beta Z_\dollar + \frac{1}{p} J_p = \beta (e_0 - e_1) \hat{v}^T \iota(A'_\dollar) + \frac{1}{p} J_p.$$
     By Lemma 2, there exists a unitary $U_\dollar \in U(p)$ with $\Phi(U_\dollar) = D_\dollar$.

4. **Product identity:** For any $w = w_1 \cdots w_\ell \in \Sigma^*$ ($\ell = |w| \ge 0$), since $\iota(B) J_p = J_p \iota(B) = 0$ (Lemma 1.1), $\iota$ is multiplicative (Lemma 1.2), and $(\frac{1}{p} J_p)^2 = \frac{1}{p} J_p$, induction on $\ell$ gives
   $$D_{w_\ell} \cdots D_{w_1} D_\cent = \alpha^{\ell+1} \iota(A'_{w_\ell} \cdots A'_{w_1} A'_\cent) + \frac{1}{p} J_p.$$
   (Base $\ell = 0$: $D_\cent = \alpha \iota(A'_\cent) + \frac{1}{p} J_p$. Step: multiplying on the left by $\alpha \iota(A'_{w_t}) + \frac{1}{p} J_p$ annihilates both cross terms and multiplies the $\iota$ terms via Lemma 1.2.)
   Multiplying on the left by $D_\dollar = \beta (e_0 - e_1)\hat{v}^T\iota(A'_\dollar) + \frac{1}{p} J_p$, both cross terms again vanish (since $\iota(A'_\dollar) J_p = 0$ and $J_p \iota(A'_{w_\ell}\cdots A'_\cent) = 0$), yielding
   $$D_{\tilde{w}} := D_\dollar D_{w_\ell} \cdots D_{w_1} D_\cent = \beta \alpha^{\ell+1} (e_0 - e_1) \hat{v}^T \iota(A'_{\tilde{w}}) + \frac{1}{p} J_p.$$
   Therefore,
   $$e_0^T D_{\tilde{w}} e_0 = \beta \alpha^{\ell+1} \bigl(e_0^T(e_0 - e_1)\bigr) \bigl(\hat{v}^T \iota(A'_{\tilde{w}}) e_0\bigr) + \frac{1}{p} e_0^T J_p e_0 = \frac{1}{p} + \beta \alpha^{|w|+1} \bigl(f_{\mathcal{P}}(w) - \lambda\bigr).$$

5. **LaQFA execution:** Define the $p$-state LaQFA $\mathcal{M}$ with basis $\{|q_0\rangle, \dots, |q_{p-1}\rangle\}$, initial state $|q_0\rangle$, accepting set $Q_a = \{q_0\}$, and for every $\sigma \in \tilde{\Sigma}$ the transformation $T_\sigma = (U_\sigma, M_{\mathrm{std}})$, where $M_{\mathrm{std}}$ is the projective measurement in the canonical basis $\{|q_0\rangle, \dots, |q_{p-1}\rangle\}$ (whose unitary $U_\sigma$ does not depend on any measurement outcome). For any diagonal density matrix $\rho = \sum_{i \in \mathbb{Z}_p} x_i |q_i\rangle\langle q_i|$, applying $U_\sigma$ followed by $M_{\mathrm{std}}$ yields the diagonal density matrix
   $$T_\sigma(\rho) = \sum_{j \in \mathbb{Z}_p} \langle q_j | U_\sigma \rho U_\sigma^\dagger | q_j \rangle |q_j\rangle\langle q_j| = \sum_{j \in \mathbb{Z}_p} \Bigl(\sum_{i \in \mathbb{Z}_p} |U_\sigma[j, i]|^2 x_i\Bigr) |q_j\rangle\langle q_j| = \sum_{j \in \mathbb{Z}_p} (D_\sigma x)_j |q_j\rangle\langle q_j|.$$
   Starting from $\rho_0 = |q_0\rangle\langle q_0|$ (diagonal vector $e_0$), by induction the state after reading $\tilde{w} = \cent w \dollar$ is the diagonal density matrix with diagonal vector $D_{\tilde{w}} e_0$. Measuring in the standard basis and accepting on $Q_a = \{q_0\}$ (note this is idempotent with the final $M_{\mathrm{std}}$ in $T_\dollar$, and equally valid if $T_\dollar$ consists solely of $U_\dollar$ followed by the acceptance measurement) yields acceptance probability
   $$f_{\mathcal{M}}(w) = e_0^T D_{\tilde{w}} e_0 = \frac{1}{p} + \beta \alpha^{|w|+1} \bigl(f_{\mathcal{P}}(w) - \lambda\bigr).$$
   Since $\alpha > 0$ and $\beta > 0$, we have $f_{\mathcal{M}}(w) - \frac{1}{p}$ strictly positive, zero, or strictly negative exactly when $f_{\mathcal{P}}(w) - \lambda$ is strictly positive, zero, or strictly negative, respectively. $\square$

---

## Remark: Algebraic Amplitudes (and Corollary for Emptiness Problems 4 & 5)

If the entries of $A_\sigma$ and $\lambda$ are real algebraic numbers $\mathbb{A} \cap \mathbb{R}$, we may choose rational $\alpha, \beta > 0$ so that each $D_\sigma \in \mathcal{A}_p \cap \mathbb{A}^{p \times p}$ lies inside the unistochastic neighborhood of $\frac{1}{p} J_p$. Consider the real polynomial system $\widetilde{\Phi}(U, D) = 0$ on $U \in \mathbb{C}^{p \times p} \cong \mathbb{R}^{2p^2}$ consisting of:
1. $U^\dagger U - I_p = 0$ ($p$ real diagonal equations and $p(p-1)/2$ complex off-diagonal equations, i.e. $p^2$ real equations);
2. $|U_{jk}|^2 - D_{jk} = 0$ for $0 \le j, k \le p - 2$ ($(p-1)^2$ real equations, which together with (1) and $D \in \mathcal{A}_p$ force $|U_{jk}|^2 = D_{jk}$ for all $j, k \in \mathbb{Z}_p$);
3. $\operatorname{Im}(U_{0,k}\overline{F_{0,k}}) = 0$ for $0 \le k \le p-1$ and $\operatorname{Im}(U_{j,0}\overline{F_{j,0}}) = 0$ for $1 \le j \le p-1$ ($2p - 1$ real linear equations).

The equation count is $p^2 + (p-1)^2 + (2p-1) = 2p^2$. At $(U, D) = (F, \frac{1}{p} J_p)$:
- The kernel of the differential of (1) is $T_F U(p) = \{iXF : X \in \mathcal{H}_p\}$ (real dimension $p^2$).
- By Lemma 2, the differential of (2) maps $T_F U(p)$ surjectively onto $\mathbb{R}^{(p-1)^2}$, so its kernel $K \subset T_F U(p)$ has dimension $p^2 - (p-1)^2 = 2p - 1$.
- Every vector of the form $i D_L F + i F D_R$ with real diagonal $D_L = \mathrm{diag}(a_0,\dots,a_{p-1})$, $D_R = \mathrm{diag}(b_0,\dots,b_{p-1})$ lies in $K$ (since $e^{itD_L} F e^{itD_R}$ preserves all $|U_{jk}|^2$); the map $(a, b) \mapsto i D_L F + i F D_R$ vanishes iff $a_j + b_k = 0$ for all $j, k$, i.e., $a = -b = c \mathbf{1}_p$ (dimension $1$), so its image has dimension $2p - 1 = \dim K$ and hence equals $K$.
- Imposing (3) on $i D_L F + i F D_R$ yields $\operatorname{Im}(i(a_0 + b_k) |F_{0,k}|^2) = \frac{1}{p}(a_0 + b_k) = 0$ for all $k$ and $\frac{1}{p}(a_j + b_0) = 0$ for all $j$, forcing $a_j = -b_k = a_0$ for all $j, k$, hence $i D_L F + i F D_R = 0$.

Therefore $d_U \widetilde{\Phi}(F, \frac{1}{p} J_p)$ is an invertible $2p^2 \times 2p^2$ real matrix. By the Inverse Function Theorem, for $D_\sigma$ sufficiently close to $\frac{1}{p} J_p$, the solution $U_\sigma$ near $F$ is a nonsingular (hence isolated) real solution of a polynomial system with coefficients in $\mathbb{A} \cap \mathbb{R}$, so all entries of $U_\sigma$ are algebraic ($\mathbb{A}$)! (In particular, since `1PFA` emptiness Problems 4 and 5 are undecidable for rational transitions and rational cutpoints, the quantitative Inverse Function Theorem also yields an effective algebraic construction of $\mathcal{M}$ — though we leave the detailed computability writeup of Problems 4 & 5 as a separate remark, and do not claim rational-amplitude LaQFA undecidability.)

---

## What Is Not Established

- We do **not** construct rational-amplitude (i.e., $U_\sigma \in U(p) \cap \mathbb{Q}(i)^{p \times p}$) LaQFAs recognizing all rational-1PFA stochastic languages (the algebraic case $\mathbb{A}$ holds via the remark above).
- We do **not** settle whether Problems 4 & 5 are decidable for *rational*-transition LaQFAs, nor whether Problems 6 & 7 (isolated cutpoint) are decidable for LaQFAs (`Automata_and_Quantum_Computing-v28.tex` line 880).
- We do **not** settle whether the inclusions $\mathrm{KWQFA} \le \mathrm{NaQFA} \le \mathrm{BiQFA}$ are strict (line 775).
- This proof is analytic (Inverse Function Theorem) with exact algebraic verification of all algebraic identities and exact Jacobians in `verify.py` (not yet Lean-checked or externally peer-reviewed).
