# Refutation of the Weak Quantum Yao Principle for Quantum Query Complexity

## 1. Exact Target Statement and Main Results

In Mart de Graaf and Ronald de Wolf, *"On Quantum Versions of the Yao Principle"*, `arXiv:quant-ph/0109070v1` (14 Sep 2001; *STACS 2002*, LNCS 2285, pp. 347–358), §1.1 (L145–190), §2.1 (L265–310), and §5 (L976–1004), the authors define the following quantum query complexity measures for a Boolean function $f : D \to \{0, 1\}$ with $D \subseteq \{0, 1\}^N$ ($f$ is *total* if $D = \{0, 1\}^N$ and *promise* otherwise):

- A $T$-query quantum algorithm has the form $A = U_T O U_{T-1} O \cdots U_1 O U_0$ acting on $|0 \dots 0\rangle$, where each $U_k$ is a fixed input-independent unitary transformation, the oracle acts by
  $$O|i, b, z\rangle = |i, b \oplus w_i, z\rangle \qquad (i \in \{1, \dots, N\},\ b \in \{0, 1\}),$$
  and the output bit is obtained by measuring the rightmost qubit of $A|0 \dots 0\rangle$.
- Let $P_A(w) = \Pr[A(w) = 1]$ be the acceptance probability and $S_A(w) = \Pr[A(w) = f(w)]$ be the success probability on $w \in D$.
- **$Q_2(f)$** is the minimum $T$ such that a $T$-query quantum algorithm $A$ satisfies $S_A(w) \ge \frac{2}{3}$ for all $w \in D$.
- Given a probability distribution $\mu : D \to [0, 1]$, $A$ is **weakly $\frac{2}{3}$-exact** for $f$ with respect to $\mu$ iff $\mu(\{w \in D \mid P_A(w) = f(w)\}) \ge \frac{2}{3}$, and **$Q_{WE}^\mu(f)$** is the minimum query complexity of such an algorithm.

The main open problem of `quant-ph/0109070` (§1.1, §5) asks whether the **weak quantum Yao principle**
$$Q_2(f) \stackrel{?}{=} \max_\mu Q_{WE}^\mu(f) \qquad \text{(or } Q_2(f) \stackrel{?}{=} \Theta\!\left(\max_\mu Q_{WE}^\mu(f)\right)\text{)}$$
holds in general, having already proved $Q_2(f) \le \max_\mu Q_{WE}^\mu(f)$ for all $f$ (Theorem 1), refuted the strong version via Simon's problem (Theorem 2), and proved $Q_2(f) = \Theta(\max_\mu Q_{WE}^\mu(f))$ for all total symmetric functions (Theorem 3).

We **refute** the weak quantum Yao principle in the strongest possible asymptotic sense: there exists an explicit family of Boolean promise functions $f_n : D_n \to \{0, 1\}$ (on $N = 2^{n+1}$ bits) and distributions $\mu_n$ on $D_n$ whose bounded-error quantum query complexity is bounded by the absolute constant $6$, while $Q_{WE}^{\mu_n}(f_n)$ grows unboundedly with $N$.

> **Theorem 1 (Self-Contained Refutation of the Weak Quantum Yao Principle).**
> For every integer $n \ge 1$, let $M = 2^n$ and $N = 2M = 2^{n+1}$, and let $(f_n, \mu_n)$ be the Forrelation promise problem and input distribution defined in Section 2. Then:
> 1. For every $n \ge 1$, $Q_2(f_n) \le 6$.
> 2. For every $n \ge 18$,
>    $$Q_{WE}^{\mu_n}(f_n) > \frac{1}{2}\log_2\!\left(\frac{n - 5}{80}\right) = \Omega(\log \log N).$$
> In particular, for every $n \ge 327{,}686$, $Q_{WE}^{\mu_n}(f_n) \ge 7 > 6 \ge Q_2(f_n)$, and there is **no** function $F : \mathbb{N} \to \mathbb{N}$ such that $\max_\mu Q_{WE}^\mu(f) \le F(Q_2(f))$ for all finite Boolean promise functions $f$.

Theorem 1 is proved completely from scratch below using only elementary combinatorics, linear algebra, and first-year calculus. Substituting the sharper polynomial anti-concentration inequality of Meka, Nguyen, and Vu (2016) into our reduction immediately improves the asymptotic lower bound:

> **Theorem 2 (Sharpened Asymptotic Lower Bound).**
> For the same family $(f_n, \mu_n)$ of Theorem 1, $Q_2(f_n) \le 6$ while
> $$Q_{WE}^{\mu_n}(f_n) = \Omega\!\left(\frac{\log N}{\log \log N}\right).$$

**Label & Scope:** Written proof with exact-arithmetic mechanical verification of all finite circuits, algebraic identities, combinatorial lemmas, and rational constants ([`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/degraaf-dewolf-0109070-weak-quantum-yao/verify.py)). Note that $f_n$ is a *promise* Boolean function (the exact setting of de Graaf–de Wolf Theorem 2 and §5). Whether $Q_2(f) = \Theta(\max_\mu Q_{WE}^\mu(f))$ holds for all *total* or all *monotone* Boolean functions remains open.

---

## 2. Construction of $(f_n, \mu_n)$ and Polynomial Representation

Fix an integer $n \ge 1$, let $M = 2^n$ and $N = 2M = 2^{n+1}$. Identify the $N$ input coordinates with $\{0, 1\} \times \{0, 1\}^n$, writing $w = (x, y) \in \{0, 1\}^M \times \{0, 1\}^M$, and associate the sign vectors $X, Y \in \{-1, +1\}^M$ via
$$X_a = (-1)^{x_a} = 1 - 2 x_a, \qquad Y_b = (-1)^{y_b} = 1 - 2 y_b \qquad (a, b \in \{0, 1\}^n).$$
Let $H_n \in \mathbb{R}^{M \times M}$ be the normalized Walsh–Hadamard matrix with entries $(H_n)_{b, a} = (-1)^{a \cdot b}/\sqrt{M}$, where $a \cdot b = \sum_{j=1}^n a_j b_j \pmod 2$. Note that $H_n$ is symmetric and orthogonal ($H_n^T = H_n$, $H_n^2 = I_M$). Define the Forrelation functional (Aaronson–Ambainis 2014):
$$\Phi(X, Y) := \frac{1}{M}\langle Y, H_n X \rangle = \frac{1}{M^{3/2}} \sum_{a, b \in \{0, 1\}^n} (-1)^{a \cdot b} X_a Y_b.$$

Define the disjoint promise sets $D_{n, 0}, D_{n, 1} \subseteq \{0, 1\}^N$ and the promise Boolean function $f_n : D_n \to \{0, 1\}$ ($D_n = D_{n, 0} \cup D_{n, 1}$) by
$$D_{n, 0} := \left\{(x, y) \in \{0, 1\}^N : |\Phi(X, Y)| \le \frac{1}{4}\right\}, \qquad D_{n, 1} := \left\{(x, y) \in \{0, 1\}^N : \Phi(X, Y) \ge \frac{4}{7}\right\},$$
with $f_n(w) = 0$ for $w \in D_{n, 0}$ and $f_n(w) = 1$ for $w \in D_{n, 1}$.

Define two base probability distributions on $\{0, 1\}^N$:
- $\mathbf{U}$ is the uniform distribution on $\{0, 1\}^N$ (equivalently, $X, Y$ i.i.d. uniform on $\{-1, +1\}^M$).
- $\widetilde{\nu}_1$ is the discrete distribution on $\{0, 1\}^N$ defined by drawing $g \sim \mathcal{N}(0, I_M)$ and setting $X_a = \mathrm{sgn}(g_a)$ and $Y_b = \mathrm{sgn}((H_n g)_b)$ for all $a, b \in \{0, 1\}^n$. Since $\bigcup_{a} \{g_a = 0\} \cup \bigcup_b \{(H_n g)_b = 0\}$ is a finite union of hyperplanes in $\mathbb{R}^M$ of Lebesgue measure $0$, $(X, Y) \in \{-1, +1\}^{2M}$ is almost surely well-defined, giving a bona fide discrete distribution $\widetilde{\nu}_1$ on $\{0, 1\}^N$.

For all $n \ge 18$, Lemmas 2 and 4 below show that $\mathbf{U}(D_{n, 0}) > 0$ and $\widetilde{\nu}_1(D_{n, 1}) > 0$. We define the conditioned distributions and the hard distribution $\mu_n$ supported on $D_n$ by
$$\mu_{n, 0} := \mathbf{U}\big|_{D_{n, 0}}, \qquad \mu_{n, 1} := \widetilde{\nu}_1\big|_{D_{n, 1}}, \qquad \mu_n := \frac{1}{2}\mu_{n, 0} + \frac{1}{2}\mu_{n, 1}.$$

We recall the polynomial method of Beals–Buhrman–Cleve–Mosca–de Wolf (1998) for completeness:

> **Lemma 0 (Polynomial Degree of Quantum Query Algorithms).**
> Let $A = U_T O U_{T-1} O \cdots U_1 O U_0$ be any $T$-query quantum algorithm in the model of `quant-ph/0109070` §2.1 on $N$ input bits $w \in \{0, 1\}^N$. Then $P_A(w)$ agrees on $\{0, 1\}^N$ with a unique real multilinear polynomial $q(z_1, \dots, z_N)$ of degree at most $2T$ in the sign variables $z_i = (-1)^{w_i} \in \{-1, +1\}$.

*Proof.* We prove by induction on $t \in \{0, \dots, T\}$ that every computational basis amplitude of the state after $t$ queries is a complex polynomial of degree at most $t$ in $w_1, \dots, w_N$. For $t = 0$, $U_0|0\dots 0\rangle$ has constant (degree-$0$) amplitudes. Applying an input-independent unitary $U_t$ replaces amplitudes by $\mathbb{C}$-linear combinations, preserving degree. Applying $O|i, b, z\rangle = |i, b \oplus w_i, z\rangle$ replaces the amplitude $\alpha_{i, b, z}$ by $(1 - w_i)\alpha_{i, b, z} + w_i \alpha_{i, 1-b, z}$, increasing degree by at most $1$. Thus after $T$ queries, measuring the rightmost qubit gives $P_A(w) = \sum_{s : \text{last bit} = 1} |\alpha_s(w)|^2 = \sum_s \alpha_s(w)\overline{\alpha_s(w)}$, a real polynomial of degree at most $2T$ in $w_1, \dots, w_N$. Substituting $w_i = (1 - z_i)/2$ preserves degree $\le 2T$, and reducing $z_i^2 = 1$ on $\{-1, +1\}^N$ yields the unique multilinear polynomial $q(z)$ of degree $\le 2T$. $\square$

---

## 3. Constant Upper Bound: $Q_2(f_n) \le 6$

> **Proposition 1.** For every integer $n \ge 1$, $Q_2(f_n) \le 6$.

*Proof.* First construct a $2$-query quantum algorithm $A_0 = U_2 O U_1 O U_0$ on $n + 3$ qubits organized into four registers: a $1$-qubit selector `sel`, an $n$-qubit index `idx`, a $1$-qubit oracle target `tgt`, and a $1$-qubit output flag `out` (the rightmost qubit). The oracle $O$ acts on `(sel, idx, tgt)` by
$$O|0, a, b, o\rangle = |0, a, b \oplus x_a, o\rangle, \qquad O|1, b, c, o\rangle = |1, b, c \oplus y_b, o\rangle.$$
Start in $|0\rangle_{\text{sel}}|0^n\rangle_{\text{idx}}|0\rangle_{\text{tgt}}|0\rangle_{\text{out}}$:
1. Apply $U_0 := I_{\text{sel}} \otimes H^{\otimes n}_{\text{idx}} \otimes (H X)_{\text{tgt}} \otimes I_{\text{out}}$ to prepare $\frac{1}{\sqrt{M}}\sum_{a \in \{0,1\}^n} |0, a\rangle|-\rangle|0\rangle$, where $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$.
2. Apply Query 1 ($O$). Since $O|0, a, -\rangle = (-1)^{x_a}|0, a, -\rangle = X_a |0, a, -\rangle$, the state becomes $\frac{1}{\sqrt{M}}\sum_a X_a |0, a\rangle|-\rangle|0\rangle$.
3. Apply $U_1 := X_{\text{sel}} \otimes H^{\otimes n}_{\text{idx}} \otimes I_{\text{tgt}} \otimes I_{\text{out}}$, yielding $\frac{1}{\sqrt{M}}\sum_{b \in \{0,1\}^n} (H_n X)_b |1, b\rangle|-\rangle|0\rangle$.
4. Apply Query 2 ($O$), yielding $\frac{1}{\sqrt{M}}\sum_b Y_b (H_n X)_b |1, b\rangle|-\rangle|0\rangle$.
5. Apply $U_2 := C_{\text{flag}} \cdot \big(X_{\text{sel}} \otimes H^{\otimes n}_{\text{idx}} \otimes (X H)_{\text{tgt}} \otimes I_{\text{out}}\big)$, where $C_{\text{flag}}$ flips `out` iff `(sel, idx, tgt) = (0, 0^n, 0)`. Before $C_{\text{flag}}$, the amplitude on $|0, 0^n, 0, 0\rangle$ is $\frac{1}{M}\sum_b Y_b (H_n X)_b = \Phi(X, Y)$. Hence after $U_2$, the state is
   $$|\Psi(w)\rangle = \Phi(X, Y)|0, 0^n, 0\rangle|1\rangle_{\text{out}} + |\perp(w)\rangle|0\rangle_{\text{out}},$$
   with $\||\perp(w)\rangle\|^2 = 1 - \Phi(X, Y)^2$ and acceptance probability $P_{A_0}(w) = \Phi(X, Y)^2$.

Now define the $6$-query algorithm $A_3$ on $3(n + 3) + 1$ qubits consisting of three disjoint $(n + 3)$-qubit registers $R^{(1)}, R^{(2)}, R^{(3)}$ plus one final rightmost output qubit `out_final`, all initialized to $|0\rangle$. Run $A_0$ on $R^{(1)}$ (2 queries); swap $R^{(1)}$ with $R^{(2)}$ into the oracle register and run $A_0$ on $R^{(2)}$ (2 queries); swap $R^{(2)}$ with $R^{(3)}$ and run $A_0$ on $R^{(3)}$ (2 queries). Because the workspace registers are untouched by $O$ during each block, the joint state of $R^{(1)} \otimes R^{(2)} \otimes R^{(3)}$ after 6 queries is the exact tensor product $|\Psi(w)\rangle^{\otimes 3}$. Finally, apply the reversible unitary 3-bit OR gate $|o_1, o_2, o_3, \text{out\_final}\rangle \mapsto |o_1, o_2, o_3, \text{out\_final} \oplus (o_1 \vee o_2 \vee o_3)\rangle$ to the three flag qubits and `out_final`, and measure `out_final`. The squared norm of the $(o_1, o_2, o_3) = (0, 0, 0)$ subspace is $(1 - \Phi(X, Y)^2)^3$, so
$$P_{A_3}(w) = 1 - \big(1 - \Phi(X, Y)^2\big)^3.$$
- For every $w \in D_{n, 0}$, $|\Phi(X, Y)| \le \frac{1}{4}$, so $\Phi^2 \le \frac{1}{16}$ and
  $$P_{A_3}(w) \le 1 - \left(\frac{15}{16}\right)^3 = \frac{721}{4096} < \frac{1}{3}, \qquad S_{A_3}(w) = 1 - P_{A_3}(w) > \frac{2}{3}.$$
- For every $w \in D_{n, 1}$, $\Phi(X, Y) \ge \frac{4}{7}$, so $\Phi^2 \ge \frac{16}{49}$ and
  $$P_{A_3}(w) \ge 1 - \left(\frac{33}{49}\right)^3 = \frac{81712}{117649} > \frac{2}{3}, \qquad S_{A_3}(w) = P_{A_3}(w) > \frac{2}{3}.$$
Thus $A_3$ computes $f_n$ with bounded error $\le \frac{1}{3}$ on all of $D_n$ using $6$ queries, proving $Q_2(f_n) \le 6$. $\square$

---

## 4. Promise Mass Concentration under $\mathbf{U}$ and $\widetilde{\nu}_1$

> **Lemma 2 (Uniform Concentration on $D_{n, 0}$).**
> For every $n \ge 1$, $\mathbb{E}_{\mathbf{U}}[\Phi(X, Y)^2] = \frac{1}{M}$ and $\delta_0 := \mathbf{U}(D_{n, 0}^c) \le \frac{16}{M}$.

*Proof.* Under $\mathbf{U}$, the $2M$ signs $X_a, Y_b \in \{-1, +1\}$ are independent and mean zero, so $\mathbb{E}_{\mathbf{U}}[X_a Y_b X_{a'} Y_{b'}] = \delta_{a, a'}\delta_{b, b'}$. Expanding $\Phi(X, Y)^2 = M^{-3}\sum_{a,b,a',b'} (-1)^{a\cdot b + a'\cdot b'} X_a Y_b X_{a'} Y_{b'}$ gives $\mathbb{E}_{\mathbf{U}}[\Phi^2] = M^{-3} \cdot M^2 = \frac{1}{M}$. By Markov's inequality,
$$\mathbf{U}(D_{n, 0}^c) = \Pr_{\mathbf{U}}\!\left[\Phi(X, Y)^2 > \frac{1}{16}\right] \le \frac{1/M}{1/16} = \frac{16}{M}. \qquad \square$$

Next we establish Price's identity for bivariate Gaussians directly by calculus, yielding both Sheppard's formula and an explicit $O(1/M)$ variance bound for $\Phi$ under $\widetilde{\nu}_1$.

> **Lemma 3 (Price's Identity and Sheppard's Formula).**
> For $\tau \in (-1, 1)$, let $\phi_\tau(u, v) := \frac{1}{2\pi\sqrt{1-\tau^2}} \exp\!\left(-\frac{u^2 + v^2 - 2\tau uv}{2(1-\tau^2)}\right)$ be the standard bivariate normal density with correlation $\tau$, and for $t_1, t_2 \in \mathbb{R}$ set
> $$F(\tau; t_1, t_2) := \iint_{\mathbb{R}^2} \mathrm{sgn}(t_1 + u)\,\mathrm{sgn}(t_2 + v)\,\phi_\tau(u, v)\,du\,dv.$$
> Then for all $\tau \in [-\frac{1}{2}, \frac{1}{2}]$ and all $t_1, t_2 \in \mathbb{R}$,
> $$\frac{\partial F}{\partial \tau}(\tau; t_1, t_2) = 4\,\phi_\tau(-t_1, -t_2).$$
> In particular, $F(\tau; 0, 0) = \frac{2}{\pi}\arcsin(\tau)$ for all $|\tau| \le \frac{1}{2}$.

*Proof.* Set $s = 1 - \tau^2$ and $Q = u^2 + v^2 - 2\tau uv$. Direct differentiation yields
$$\frac{\partial \phi_\tau}{\partial u} = -\frac{u - \tau v}{s}\phi_\tau, \qquad \frac{\partial^2 \phi_\tau}{\partial u\,\partial v} = \frac{\tau s + (u - \tau v)(v - \tau u)}{s^2}\phi_\tau = \frac{\tau s + (1 + \tau^2)uv - \tau(u^2 + v^2)}{s^2}\phi_\tau,$$
while differentiating $\phi_\tau$ with respect to $\tau$ gives
$$\frac{\partial \phi_\tau}{\partial \tau} = \left(\frac{\tau}{s} - \frac{(-2uv)s - Q(-2\tau)}{2s^2}\right)\phi_\tau = \frac{\tau s + uv(1-\tau^2) - \tau(u^2 + v^2 - 2\tau uv)}{s^2}\phi_\tau = \frac{\partial^2 \phi_\tau}{\partial u\,\partial v}.$$
For $|\tau| \le \frac{1}{2}$, we have $Q/(2s) \ge (1 - |\tau|)(u^2 + v^2)/(2s) = (u^2 + v^2)/(2(1 + |\tau|)) \ge (u^2 + v^2)/3$, so $|\partial_\tau \phi_\tau(u, v)|$ is uniformly bounded by a polynomial in $(u, v)$ times $e^{-(u^2+v^2)/3}$, which lies in $L^1(\mathbb{R}^2)$. By the dominated convergence theorem, we may differentiate $F$ under the integral sign on each of the four quadrants defined by $u \gtrless -t_1$, $v \gtrless -t_2$, substitute $\partial_\tau \phi_\tau = \partial_u \partial_v \phi_\tau$, and apply the fundamental theorem of calculus twice (using $\phi_\tau(\pm\infty, \cdot) = \phi_\tau(\cdot, \pm\infty) = 0$):
$$\frac{\partial F}{\partial \tau}(\tau; t_1, t_2) = \left(\int_{-t_1}^\infty\!\!\int_{-t_2}^\infty - \int_{-\infty}^{-t_1}\!\!\int_{-t_2}^\infty - \int_{-t_1}^\infty\!\!\int_{-\infty}^{-t_2} + \int_{-\infty}^{-t_1}\!\!\int_{-\infty}^{-t_2}\right) \frac{\partial^2 \phi_\tau}{\partial u\,\partial v}\,du\,dv = 4\,\phi_\tau(-t_1, -t_2).$$
At $t_1 = t_2 = 0$, since $F(0; 0, 0) = 0$, integrating $\partial_\tau F(\tau; 0, 0) = \frac{2}{\pi\sqrt{1-\tau^2}}$ from $0$ to $\tau$ gives $F(\tau; 0, 0) = \frac{2}{\pi}\arcsin(\tau)$. $\square$

> **Lemma 4 (Mean, Variance, and Concentration under $\widetilde{\nu}_1$).**
> For every integer $n \ge 3$ ($M = 2^n \ge 8$),
> $$\mathbb{E}_{\widetilde{\nu}_1}[\Phi(X, Y)] \ge \frac{2}{\pi}, \qquad \mathrm{Var}_{\widetilde{\nu}_1}(\Phi(X, Y)) \le \frac{26}{M}, \qquad \delta_1 := \widetilde{\nu}_1(D_{n, 1}^c) \le \frac{6656}{M}.$$

*Proof.* Let $g \sim \mathcal{N}(0, I_M)$, $X_a = \mathrm{sgn}(g_a)$, $Y_b = \mathrm{sgn}((H_n g)_b)$, and $\rho_{ab} := (H_n)_{b, a} = (-1)^{a\cdot b}/\sqrt{M}$.

*Mean.* For each pair $(a, b)$, $(g_a, (H_n g)_b)$ is bivariate standard normal with correlation $\rho_{ab}$ ($|\rho_{ab}| = M^{-1/2} < \frac{1}{2}$ for $M \ge 8$). By Lemma 3, $\mathbb{E}[X_a Y_b] = \frac{2}{\pi}\arcsin(\rho_{ab}) = (-1)^{a\cdot b}\frac{2}{\pi}\arcsin(M^{-1/2})$. Since $\arcsin(u) = \int_0^u (1 - t^2)^{-1/2}\,dt \ge u$ for $u \in [0, 1)$,
$$\mathbb{E}_{\widetilde{\nu}_1}[\Phi(X, Y)] = \frac{1}{M^{3/2}} \cdot M^2 \cdot \frac{2}{\pi}\arcsin(M^{-1/2}) = \frac{2}{\pi}\sqrt{M}\arcsin(M^{-1/2}) \ge \frac{2}{\pi}.$$

*Second moment.* Expand
$$\mathbb{E}_{\widetilde{\nu}_1}[\Phi(X, Y)^2] = \frac{1}{M^3} \sum_{a, b, a', b' \in \{0, 1\}^n} (-1)^{a\cdot b + a'\cdot b'} \mathbb{E}\big[X_a X_{a'} Y_b Y_{b'}\big].$$
Split the $M^4$ terms into four cases:
1. $a = a', b = b'$ ($M^2$ terms): each equals $1$, contributing $M^2 / M^3 = \frac{1}{M}$.
2. $a = a', b \ne b'$: $X_a^2 = 1$, while $(H_n g)_b$ and $(H_n g)_{b'}$ are uncorrelated (since $(H_n H_n^T)_{b, b'} = 0$) hence independent symmetric Gaussians, so $\mathbb{E}[Y_b Y_{b'}] = 0$.
3. $a \ne a', b = b'$: $Y_b^2 = 1$, while $g_a$ and $g_{a'}$ are independent symmetric Gaussians, so $\mathbb{E}[X_a X_{a'}] = 0$.
4. $a \ne a', b \ne b'$ ($M^2(M-1)^2$ terms): orthogonal projection onto $\mathrm{span}\{g_a, g_{a'}\}$ decomposes
   $$(H_n g)_b = m_3 + \sigma U, \qquad (H_n g)_{b'} = m_4 + \sigma V,$$
   where $m_3 = \rho_{ab} g_a + \rho_{a'b} g_{a'}$, $m_4 = \rho_{ab'} g_a + \rho_{a'b'} g_{a'}$, $\sigma = \sqrt{1 - 2/M} \ge \sqrt{3/4}$, and $(U, V)$ is bivariate standard normal independent of $(g_a, g_{a'})$ with correlation
   $$\tau_0 = -\frac{\rho_{ab}\rho_{ab'} + \rho_{a'b}\rho_{a'b'}}{\sigma^2}, \qquad |\tau_0| \le \frac{2/M}{3/4} = \frac{8}{3M} \le \frac{1}{3} < \frac{1}{2}.$$
   Let $t_1 := m_3/\sigma$ and $t_2 := m_4/\sigma$. Since $\sigma > 0$, conditioning on $(g_a, g_{a'})$ yields
   $$\mathbb{E}[Y_b Y_{b'} \mid g_a, g_{a'}] = F(\tau_0; t_1, t_2) = F(0; t_1, t_2) + \int_0^{\tau_0} 4\,\phi_\tau(-t_1, -t_2)\,d\tau.$$

   *Part A ($F(0; t_1, t_2)$).* When $\tau = 0$, $U$ and $V$ are independent, so $F(0; t_1, t_2) = f(t_1) f(t_2)$ where $f(t) = \mathbb{E}_U[\mathrm{sgn}(t + U)] = \sqrt{\frac{2}{\pi}}\int_0^t e^{-u^2/2}\,du$. Put $\ell(t) := \sqrt{\frac{2}{\pi}}t$. Since $0 \le 1 - e^{-u^2/2} \le u^2/2$ for all $u \in \mathbb{R}$, we have $|f(t)| \le |\ell(t)| \le |t|$ and $|f(t) - \ell(t)| \le \sqrt{\frac{2}{\pi}}\frac{|t|^3}{6} \le \frac{|t|^3}{6}$. Therefore
   $$|f(t_1)f(t_2) - \ell(t_1)\ell(t_2)| \le |f(t_1) - \ell(t_1)||f(t_2)| + |\ell(t_1)||f(t_2) - \ell(t_2)| \le \frac{1}{6}(|t_1|^3|t_2| + |t_1||t_2|^3) \le \frac{1}{6}(t_1^4 + t_2^4),$$
   where the last step uses $t_1^4 + t_2^4 - |t_1|^3|t_2| - |t_1||t_2|^3 = (|t_1| - |t_2|)^2(t_1^2 + |t_1 t_2| + t_2^2) \ge 0$. Since $t_1, t_2 \sim \mathcal{N}(0, \frac{2}{\sigma^2 M})$, we have $\mathbb{E}[t_1^4] = \mathbb{E}[t_2^4] = 3(\frac{2}{\sigma^2 M})^2 = \frac{12}{\sigma^4 M^2}$, so the error term satisfies
   $$\frac{1}{6}\mathbb{E}[t_1^4 + t_2^4] = \frac{4}{\sigma^4 M^2} \le \frac{4}{(3/4)^2 M^2} = \frac{64}{9M^2} < \frac{8}{M^2}.$$
   For the leading term $\ell(t_1)\ell(t_2) = \frac{2}{\pi\sigma^2} m_3 m_4$, since $g_a \perp g_{a'}$ with $\mathbb{E}[\mathrm{sgn}(g_a)] = 0$ and $\mathbb{E}[|g_a|] = \sqrt{2/\pi}$,
   $$\mathbb{E}[X_a X_{a'}\ell(t_1)\ell(t_2)] = \frac{2}{\pi\sigma^2}(\rho_{ab}\rho_{a'b'} + \rho_{a'b}\rho_{ab'})\,\mathbb{E}[|g_a|]^2 = \frac{4}{\pi^2\sigma^2 M}\!\left((-1)^{a\cdot b + a'\cdot b'} + (-1)^{a'\cdot b + a\cdot b'}\right).$$
   Multiplying by $(-1)^{a\cdot b + a'\cdot b'}$ and summing over all $a \ne a'$, $b \ne b'$ gives
   $$\frac{4}{\pi^2\sigma^2 M}\!\left(M^2(M - 1)^2 + \sum_{a \ne a'}\sum_{b \ne b'} (-1)^{(a \oplus a') \cdot (b \oplus b')}\right).$$
   For every $a \ne a'$, setting $d = a \oplus a' \ne 0^n$, we have $\sum_{b \ne b'} (-1)^{d\cdot(b\oplus b')} = (\sum_b (-1)^{d\cdot b})^2 - M = -M < 0$. Hence dividing by $M^3$, the total leading Part A contribution is at most
   $$\frac{4}{\pi^2 \sigma^2} = \frac{4}{\pi^2}\!\left(1 + \frac{2/M}{1 - 2/M}\right) \le \frac{4}{\pi^2} + \frac{4}{\pi^2}\cdot\frac{8}{3M} < \frac{4}{\pi^2} + \frac{2}{M},$$
   using $\pi > 3 \implies \frac{32}{3\pi^2} < \frac{32}{27} < 2$.

   *Part B ($\int_0^{\tau_0} 4\phi_\tau(-t_1, -t_2)\,d\tau$).* Set $c(\tau) := 4\phi_\tau(0, 0) = \frac{2}{\pi\sqrt{1-\tau^2}}$. Since $c(\tau)$ does not depend on $(g_a, g_{a'})$, $\mathbb{E}[X_a X_{a'} c(\tau)] = 0$. For $|\tau| \le \frac{1}{2}$, we have $c(\tau) \le \frac{4}{\pi\sqrt{3}} < \frac{4}{3\sqrt{3}} < 1$ (as $16 < 27$) and
   $$0 \le \frac{t_1^2 + t_2^2 - 2\tau t_1 t_2}{2(1-\tau^2)} \le \frac{(1 + |\tau|)(t_1^2 + t_2^2)}{2(1 - \tau^2)} = \frac{t_1^2 + t_2^2}{2(1 - |\tau|)} \le t_1^2 + t_2^2.$$
   Using $1 - e^{-x} \le x$ ($x \ge 0$), $|4\phi_\tau(-t_1, -t_2) - c(\tau)| \le c(\tau)(t_1^2 + t_2^2) \le t_1^2 + t_2^2$. Since $\mathbb{E}[t_1^2 + t_2^2] = \frac{4}{\sigma^2 M} \le \frac{16}{3M}$ and $\mathbb{E}[X_a X_{a'} \int_0^{\tau_0} c(\tau)\,d\tau] = 0$,
   $$\left|\mathbb{E}\!\left[X_a X_{a'} \int_0^{\tau_0} 4\phi_\tau(-t_1, -t_2)\,d\tau\right]\right| = \left|\mathbb{E}\!\left[X_a X_{a'} \int_0^{\tau_0} \big(4\phi_\tau(-t_1, -t_2) - c(\tau)\big)\,d\tau\right]\right| \le |\tau_0|\,\mathbb{E}[t_1^2 + t_2^2] \le \frac{8}{3M}\cdot\frac{16}{3M} = \frac{128}{9M^2} < \frac{15}{M^2}.$$

Combining Cases 1–4 and subtracting $\mathbb{E}[\Phi]^2 \ge \frac{4}{\pi^2}$, we obtain (using $M^2(M-1)^2 / M^3 < M$):
$$\mathrm{Var}_{\widetilde{\nu}_1}(\Phi(X, Y)) \le \frac{1 + 2 + 8 + 15}{M} = \frac{26}{M}.$$
Finally, since $\pi < \frac{22}{7}$, we have $\frac{2}{\pi} - \frac{4}{7} > \frac{7}{11} - \frac{4}{7} = \frac{5}{77} > \frac{1}{16}$ (as $80 > 77$). By Chebyshev's inequality,
$$\delta_1 = \Pr_{\widetilde{\nu}_1}\!\left[\Phi(X, Y) < \frac{4}{7}\right] \le \Pr_{\widetilde{\nu}_1}\!\left[|\Phi - \mathbb{E}[\Phi]| > \frac{1}{16}\right] \le \frac{26/M}{(1/16)^2} = \frac{6656}{M}. \qquad \square$$

We also record the elementary conditioning total-variation bound:

> **Fact 1 (Conditioning TV Bound).**
> For any probability distribution $\nu$ on a finite set $\Omega$, any event $E \subseteq \Omega$ with $\nu(E^c) = \delta < 1$, and any event $B \subseteq \Omega$, we have $|\nu|_E(B) - \nu(B)| \le \delta$.

*Proof.* Write $\nu|_E(B) - \nu(B) = \frac{\delta\,\nu(B \cap E) - (1 - \delta)\,\nu(B \cap E^c)}{1 - \delta}$. Since $0 \le \nu(B \cap E) \le 1 - \delta$ and $0 \le \nu(B \cap E^c) \le \delta$, the difference lies in $[-\delta, +\delta]$. $\square$

---

## 5. Self-Contained Matching Anti-Concentration and the Zero-Set Decision Tree Theorem

In this section we prove from first principles that the exact zero set $Z(q) = \{z \in \{-1, +1\}^N : q(z) = 0\}$ of any degree-$d$ real multilinear polynomial $q$ can be approximated *from the inside* under $\mathbf{U}$ by the identically-zero leaves of a low-depth deterministic decision tree.

> **Lemma 5 (Sperner / Erdős–Littlewood–Offord and Central Binomial Bound).**
> Let $r \ge 1$ and let $P(\xi) = c_0 + \sum_{i=1}^r c_i \xi_i$ with $c_1, \dots, c_r \in \mathbb{R} \setminus \{0\}$. For $\xi$ uniform on $\{-1, +1\}^r$,
> $$\Pr_\xi[P(\xi) = 0] \le \frac{\binom{r}{\lfloor r/2 \rfloor}}{2^r} \le \frac{1}{\sqrt{r + 1}} < \frac{1}{\sqrt{r}}.$$

*Proof.* Negating $\xi_i$ whenever $c_i < 0$ preserves the uniform distribution on $\{-1, +1\}^r$, so assume $c_i > 0$ for all $i \in [r]$. Identify $\xi \in \{-1, +1\}^r$ with $A(\xi) = \{i \in [r] : \xi_i = +1\} \subseteq [r]$. If $A(\xi) \subsetneq A(\xi')$, then $P(\xi') - P(\xi) = 2\sum_{i \in A(\xi') \setminus A(\xi)} c_i > 0$, so $\mathcal{F} := \{A(\xi) : P(\xi) = 0\}$ is an antichain in $2^{[r]}$. Every maximal chain $\emptyset = C_0 \subsetneq C_1 \subsetneq \dots \subsetneq C_r = [r]$ contains at most one set in $\mathcal{F}$, and each $A \in \mathcal{F}$ lies in $|A|!(r - |A|)!$ of the $r!$ maximal chains, giving the LYM inequality $\sum_{A \in \mathcal{F}} \binom{r}{|A|}^{-1} \le 1$, hence $|\mathcal{F}| \le \binom{r}{\lfloor r/2 \rfloor}$.

For the binomial bound, set $a_r := \binom{r}{\lfloor r/2 \rfloor} / 2^r$. Notice that $a_{2m-1} = \binom{2m-1}{m-1}/2^{2m-1} = \binom{2m}{m}/2^{2m} = a_{2m}$, so it suffices to show $a_{2m}^2 \le \frac{1}{2m+1}$ for all $m \ge 1$ (which also gives $a_{2m-1}^2 = a_{2m}^2 \le \frac{1}{2m+1} < \frac{1}{2m}$). For $m = 1$, $a_2^2 = \frac{1}{4} \le \frac{1}{3}$. For $m \to m + 1$,
$$\frac{a_{2m+2}^2}{a_{2m}^2} = \left(\frac{2m+1}{2m+2}\right)^2 = \frac{(2m+1)^2}{(2m+2)^2} < \frac{2m+1}{2m+3},$$
since $(2m+1)(2m+3) = 4m^2 + 8m + 3 < 4m^2 + 8m + 4 = (2m+2)^2$. Induction completes the proof. $\square$

> **Lemma 6 (Diagonal-Matrix Anti-Sparsity).**
> Let $W \in \mathbb{R}^{r \times r}$ have nonzero diagonal entries ($W_{j, j} \ne 0$ for all $j \in [r]$), and let $S \ge 2$ be an integer. Let $x, x'$ be independent uniformly random vectors in $\{-1, +1\}^r$, and let $N(x - x') := |\{j \in [r] : (W(x - x'))_j \ne 0\}|$. Then
> $$\Pr_{x, x'}\!\left[N(x - x') < \left\lceil \frac{r}{16 S} \right\rceil\right] \le \max\!\left(\sqrt{\frac{2}{S}},\ \frac{16 S}{r}\right).$$

*Proof.* For each row $j \in [r]$, let $s_j := |\{i \in [r] : W_{j, i} \ne 0\}| \ge 1$. Put $m := \lceil \frac{r}{16 S} \rceil$.

*Case 1: At least $r/2$ rows satisfy $s_j \ge S$.* Let $L := \{j \in [r] : s_j \ge S\}$, so $|L| \ge r/2$. For each $j \in L$, $(W(x - x'))_j = \sum_{i : W_{j,i} \ne 0} W_{j,i} x_i + \sum_{i : W_{j,i} \ne 0} (-W_{j,i}) x'_i$ is a linear form in $2 s_j \ge 2S$ independent uniform $\pm 1$ variables with all coefficients nonzero. By Lemma 5, $\Pr[(W(x - x'))_j = 0] \le \frac{1}{\sqrt{2S}}$. Letting $Z_L := |\{j \in L : (W(x - x'))_j = 0\}|$, we have $\mathbb{E}[Z_L] \le |L|/\sqrt{2S}$, so Markov's inequality yields
$$\Pr\!\left[Z_L > \frac{|L|}{2}\right] \le \frac{|L|/\sqrt{2S}}{|L|/2} = \sqrt{\frac{2}{S}}.$$
Whenever $Z_L \le |L|/2$, we have $N(x - x') \ge |L|/2 \ge r/4 > \frac{r}{16S}$ (since $S \ge 2$), and since $N(x - x')$ is an integer, $N(x - x') \ge \lceil \frac{r}{16S} \rceil = m$.

*Case 2: Fewer than $r/2$ rows satisfy $s_j \ge S$.* Let $I := \{j \in [r] : s_j \le S - 1\}$, so $|I| > r/2$. Form the undirected graph $G = (I, E)$ where $\{i, j\} \in E$ ($i \ne j$) iff $W_{i,j} \ne 0$ or $W_{j,i} \ne 0$. Since $W_{j,j} \ne 0$, each $j \in I$ has at most $s_j - 1 \le S - 2$ indices $i \in I \setminus \{j\}$ with $W_{j, i} \ne 0$, so $|E| \le |I|(S - 2)$ and $\sum_{v \in I}(\deg_G(v) + 1) = 2|E| + |I| \le (2S - 3)|I| < 2S|I|$. Choosing a uniformly random ordering of $I$ and taking all vertices appearing before all their neighbors yields an independent set $J \subseteq I$ of expected size $\sum_{v \in I} \frac{1}{\deg_G(v) + 1}$ (Caro–Wei); by Cauchy–Schwarz, there exists an independent set $J \subseteq I$ with
$$|J| \ge \sum_{v \in I} \frac{1}{\deg_G(v) + 1} \ge \frac{|I|^2}{\sum_{v \in I}(\deg_G(v) + 1)} > \frac{|I|}{2S} > \frac{r}{4S}.$$
For every $j \in J$ and $i \in J \setminus \{j\}$, $W_{j, i} = 0$. Condition on all pairs $(x_i, x'_i)$ for $i \notin J$. Then for each $j \in J$, $(W(x - x'))_j = W_{j,j}(x_j - x'_j) + c_j$ where $c_j$ is fixed and $W_{j, j} \ne 0$. As $(x_j, x'_j)$ varies uniformly over $\{-1, +1\}^2$, $x_j - x'_j$ takes values $-2, 0, +2$ with probabilities $\frac{1}{4}, \frac{1}{2}, \frac{1}{4}$, so at most one value yields $0$; hence the indicators $Y_j := \mathbf{1}[(W(x - x'))_j \ne 0]$ ($j \in J$) are mutually independent with $p_j := \mathbb{E}[Y_j] \ge \frac{1}{2}$. For $Y := \sum_{j \in J} Y_j$, $\mathbb{E}[Y] \ge |J|/2$ and $\mathrm{Var}(Y) = \sum_{j \in J} p_j(1 - p_j) \le |J|/4$. By Chebyshev's inequality,
$$\Pr\!\left[Y < \frac{|J|}{4}\right] \le \Pr\!\left[|Y - \mathbb{E}[Y]| > \frac{|J|}{4}\right] \le \frac{|J|/4}{(|J|/4)^2} = \frac{4}{|J|} < \frac{16 S}{r}.$$
Whenever $Y \ge |J|/4$, we have $N(x - x') \ge Y \ge |J|/4 > \frac{r}{16 S}$, so (as $N(x - x')$ is an integer) $N(x - x') \ge \lceil \frac{r}{16 S} \rceil = m$. Averaging over the conditioning gives the bound. $\square$

> **Lemma 7 (Self-Contained Matching Anti-Concentration).**
> For every integer $d \ge 1$, define $b_d := 3 \cdot 2^d - 4$ (so $b_1 = 2$ and $b_d = 2 b_{d-1} + 4$). For every $N \ge 1$ and every real multilinear polynomial $P : \{-1, +1\}^N \to \mathbb{R}$ of degree $d$ that contains $r \ge 1$ pairwise disjoint degree-$d$ monomials $S_1, \dots, S_r \subseteq [N]$ with nonzero coefficients ($a_{S_j} \ne 0$),
> $$\Pr_{z \sim \{-1, +1\}^N}[P(z) = 0] \le 10 \cdot r^{-1/b_d}.$$

*Proof.* We induct on $d \ge 1$. For $d = 1$, conditioning on all variables outside $S_1 \cup \dots \cup S_r$ leaves $a_{S_j} \ne 0$ unchanged, so Lemma 5 gives $\Pr[P(z) = 0] \le r^{-1/2} < 10 \cdot r^{-1/b_1}$.

Now let $d \ge 2$ and assume the bound for degree $d - 1$. Fix $r \ge 1$ and let $p := \Pr_z[P(z) = 0]$.
- If $r^{4/b_d} \le 32$, then $r^{1/b_d} \le 32^{1/4} < 10$ (since $32 < 10^4$), so $10 \cdot r^{-1/b_d} > 1 \ge p$.
- Suppose $r^{4/b_d} > 32$, and set $S := \lceil r^{4/b_d} \rceil \ge 33$, so $r^{4/b_d} \le S < \frac{33}{32} r^{4/b_d} < 2 r^{4/b_d}$.
  First condition on any assignment to all variables outside $S_1 \cup \dots \cup S_r$; since $\deg(P) = d$, fixing outside variables cannot alter any degree-$d$ coefficient $a_{S_j}$ ($j \in [r]$). It suffices to bound the conditional zero probability uniformly.

  Pick one variable $u_j \in S_j$ for each $j \in [r]$, set $A := \{u_1, \dots, u_r\}$, $B := (\bigcup_{j=1}^r S_j) \setminus A$, and $S'_j := S_j \setminus \{u_j\}$ (pairwise disjoint $(d - 1)$-subsets of $B$). Write $z = (x, y)$ with $x \in \{-1, +1\}^A$ and $y \in \{-1, +1\}^B$. By Cauchy–Schwarz,
  $$p^2 = \big(\mathbb{E}_y[\Pr_x[P(x, y) = 0]]\big)^2 \le \mathbb{E}_y\big[\Pr_x[P(x, y) = 0]^2\big] = \Pr_{x, x', y}[P(x, y) = 0 \wedge P(x', y) = 0] \le \Pr_{x, x', y}[Q_{x, x'}(y) = 0],$$
  where $Q_{x, x'}(y) := P(x, y) - P(x', y)$.
  For every fixed $(x, x')$:
  1. Every monomial of $P(x, y)$ of degree $d$ in $y$ has degree $0$ in $x$, so it cancels identically in $Q_{x, x'}(y)$. Hence $\deg_y(Q_{x, x'}) \le d - 1$.
  2. For each $j \in [r]$, since $|S'_j| = d - 1$ and $\deg(P) = d$, the only monomials of $P$ whose $B$-part equals $S'_j$ are $S'_j$ (which cancels) and $S'_j \cup \{u_i\}$ ($i \in [r]$). Thus the coefficient of $\prod_{v \in S'_j} y_v$ in $Q_{x, x'}(y)$ is
     $$\Delta_j(x, x') = \sum_{i=1}^r W_{j, i} (x_i - x'_i), \qquad W_{j, i} := a_{S'_j \cup \{u_i\}}.$$
     Its diagonal entries are $W_{j, j} = a_{S_j} \ne 0$ for all $j \in [r]$.

  Let $m := \lceil \frac{r}{16 S} \rceil$ and $N(x - x') := |\{j \in [r] : \Delta_j(x, x') \ne 0\}|$. Since $b_d \ge 8$, we have $1 - \frac{4}{b_d} \ge \frac{1}{2} \ge \frac{4}{b_d}$, so
  $$m \ge \frac{r}{16 S} > \frac{r}{32 r^{4/b_d}} = \frac{1}{32} r^{1 - 4/b_d} \ge \frac{1}{32} r^{4/b_d} > 1.$$
  Whenever $N(x - x') \ge m$, $Q_{x, x'}(y)$ has degree exactly $d - 1$ and at least $m$ pairwise disjoint degree-$(d - 1)$ monomials with nonzero coefficients, so by the induction hypothesis $\Pr_y[Q_{x, x'}(y) = 0] \le 10 \cdot m^{-1/b_{d-1}}$. Combining with Lemma 6 gives
  $$p^2 \le \max\!\left(\sqrt{\frac{2}{S}},\ \frac{16 S}{r}\right) + 10 \cdot m^{-1/b_{d-1}}.$$
  We estimate each term using $r^{4/b_d} > 32$, $S < 2 r^{4/b_d}$, and $1 - \frac{4}{b_d} = \frac{b_d - 4}{b_d} = \frac{2 b_{d-1}}{b_d}$:
  - $\sqrt{\frac{2}{S}} \le \sqrt{2}\, r^{-2/b_d} < 6\, r^{-2/b_d}$;
  - $\frac{16 S}{r} < 32\, r^{-(1 - 4/b_d)} \le 32\, r^{-4/b_d} = (32\, r^{-2/b_d})\, r^{-2/b_d} < \sqrt{32}\, r^{-2/b_d} < 6\, r^{-2/b_d}$;
  - $10 \cdot m^{-1/b_{d-1}} < 10 \cdot 32^{1/b_{d-1}} r^{-\frac{1 - 4/b_d}{b_{d-1}}} \le 10\sqrt{32}\, r^{-2/b_d}$ (since $b_{d-1} \ge 2$).

  Therefore $p^2 < (6 + 10\sqrt{32})\, r^{-2/b_d} < 100\, r^{-2/b_d}$ (as $10\sqrt{32} < 94 \iff 3200 < 8836$). Taking square roots yields $p < 10 \cdot r^{-1/b_d}$, closing the induction. $\square$

> **Theorem A (Zero-Set Decision Tree Theorem).**
> Suppose that for every integer $k \ge 1$ and $\varepsilon \in (0, 1)$, there is an integer $r_k(\varepsilon) \ge 1$ such that every degree-$k$ real multilinear polynomial on $\{-1, +1\}^N$ with at least $r_k(\varepsilon)$ pairwise disjoint degree-$k$ monomials having nonzero coefficients vanishes on $\{-1, +1\}^N$ with $\mathbf{U}$-probability at most $\varepsilon$.
>
> Then for every $d \ge 0$, every $\varepsilon \in (0, 1)$, and every real multilinear polynomial $q : \{-1, +1\}^N \to \mathbb{R}$ of degree at most $d$, there exists a deterministic binary decision tree $\mathcal{T}$ on $z \in \{-1, +1\}^N$ of depth at most
> $$D(d, \varepsilon) := \sum_{k=1}^d k\,(r_k(\varepsilon) - 1)$$
> such that, letting $U \subseteq \{-1, +1\}^N$ be the union of all leaves $\ell$ of $\mathcal{T}$ on which $q|_\ell \equiv 0$ identically, we have:
> 1. $U \subseteq \{z \in \{-1, +1\}^N : q(z) = 0\}$ pointwise; and
> 2. $\Pr_{z \sim \mathbf{U}}[q(z) = 0 \text{ and } z \notin U] \le \varepsilon$.
>
> In particular, using Lemma 7 with $\varepsilon = \frac{1}{10}$ gives $r_k(\frac{1}{10}) = 100^{3 \cdot 2^k - 4}$ and, for all $d \ge 1$,
> $$D\!\left(d, \frac{1}{10}\right) < 100^{4 \cdot 2^d}.$$

*Proof.* We induct on $d \ge 0$. For $d = 0$, $q$ is constant: the empty depth-$0$ tree has $U = \{-1, +1\}^N$ if $q \equiv 0$ and $U = \emptyset$ otherwise, giving error $0 \le \varepsilon$.

For $d \ge 1$, let $\mathcal{H}_d(q)$ be the $d$-uniform hypergraph of all $d$-subsets $S \subseteq [N]$ with nonzero coefficient in $q$, and let $\mathcal{M}$ be an inclusion-maximal matching in $\mathcal{H}_d(q)$.
- If $|\mathcal{M}| \ge r_d(\varepsilon)$, then by hypothesis $\Pr_{\mathbf{U}}[q(z) = 0] \le \varepsilon$. The empty depth-$0$ tree (with $U = \emptyset$) satisfies (1) trivially and (2) with error $\Pr_{\mathbf{U}}[q(z) = 0] \le \varepsilon$.
- Otherwise $|\mathcal{M}| \le r_d(\varepsilon) - 1$. Let $V := \bigcup_{S \in \mathcal{M}} S$; then $|V| \le d(r_d(\varepsilon) - 1)$, and by maximality of $\mathcal{M}$ every edge $S \in \mathcal{H}_d(q)$ intersects $V$. Query all variables in $V$ using a complete binary tree of depth $|V|$. For each leaf assignment $\rho \in \{-1, +1\}^V$, substituting $z_i = \rho_i$ ($i \in V$) drops every degree-$d$ monomial to degree at most $d - 1$, yielding a multilinear polynomial $q_\rho$ in the remaining variables of degree at most $d - 1$. Applying the induction hypothesis to each $q_\rho$ (with the same $\varepsilon$) yields a subtree $\mathcal{T}_\rho$ of depth at most $D(d - 1, \varepsilon)$ with zero-leaf union $U_\rho \subseteq \{z' : q_\rho(z') = 0\}$ and $\Pr_{z'}[q_\rho(z') = 0 \wedge z' \notin U_\rho] \le \varepsilon$. Attaching $\mathcal{T}_\rho$ to leaf $\rho$ produces a tree $\mathcal{T}$ of depth at most $|V| + D(d - 1, \varepsilon) \le D(d, \varepsilon)$ whose zero-leaf union $U = \bigcup_\rho (\{\rho\} \times U_\rho)$ satisfies $q(z) = q_\rho(z') = 0$ identically on every leaf in $U$, and
  $$\Pr_{z \sim \mathbf{U}}[q(z) = 0 \wedge z \notin U] = \mathbb{E}_{\rho \sim \{-1, +1\}^V}\big[\Pr_{z'}[q_\rho(z') = 0 \wedge z' \notin U_\rho]\big] \le \varepsilon.$$

Finally, with Lemma 7 and $\varepsilon = \frac{1}{10}$, setting $r_k := 100^{3\cdot 2^k - 4}$ gives $10 \cdot r_k^{-1/b_k} = 10/100 = \frac{1}{10}$. Since $3\cdot 2^k - 4$ increases by at least $6$ per step,
$$D\!\left(d, \frac{1}{10}\right) \le \sum_{k=1}^d k\, 100^{3\cdot 2^k - 4} \le d\, 100^{3\cdot 2^d - 4} \sum_{j=0}^\infty 100^{-6j} < 2d \cdot 100^{3\cdot 2^d - 4} < 100^{4\cdot 2^d},$$
since $2d < 2^{2^d} < 100^{2^d}$ for all $d \ge 1$. $\square$

---

## 6. Adaptive Decision-Tree Indistinguishability via Gaussian KL Divergence

We prove Pinsker's inequality in five lines and then bound the total variation distance between $\mathbf{U}$ and $\widetilde{\nu}_1$ on any adaptive depth-$D$ decision tree.

> **Fact 2 (Pinsker's Inequality).**
> For any two probability densities $p, q$ on $\mathbb{R}^D$ with $q > 0$ everywhere and $p \ln(p/q) \in L^1(\mathbb{R}^D)$,
> $$\mathrm{TV}(p, q) := \frac{1}{2}\int_{\mathbb{R}^D} |p(v) - q(v)|\,dv \le \sqrt{\frac{1}{2} D_{\mathrm{KL}}(p \,\|\, q)}, \qquad D_{\mathrm{KL}}(p \,\|\, q) := \int_{\mathbb{R}^D} p(v)\ln\frac{p(v)}{q(v)}\,dv.$$

*Proof.* For $x > 0$, define $h(x) := (x + 2)(x\ln x - x + 1) - \frac{3}{2}(x - 1)^2$. Then $h(1) = h'(1) = h''(1) = 0$ and $h'''(x) = \frac{2(x - 1)}{x^2}$, which is negative on $(0, 1)$ and positive on $(1, \infty)$; hence $h'' \ge 0$ everywhere, so $h' \le 0$ on $(0, 1)$ and $h' \ge 0$ on $(1, \infty)$, so $h(x) \ge 0$ for all $x > 0$. Setting $x = p/q$ yields $p\ln(p/q) - p + q \ge \frac{3(p - q)^2}{2(p + 2q)}$. Integrating over $\mathbb{R}^D$ and applying Cauchy–Schwarz gives
$$\left(\int |p - q|\right)^2 \le \left(\int \frac{(p - q)^2}{p + 2q}\right)\left(\int (p + 2q)\right) \le \frac{2}{3} D_{\mathrm{KL}}(p \,\|\, q) \cdot 3 = 2 D_{\mathrm{KL}}(p \,\|\, q),$$
so $\mathrm{TV}(p, q) = \frac{1}{2}\int |p - q| \le \sqrt{\frac{1}{2} D_{\mathrm{KL}}(p \,\|\, q)}$. $\square$

> **Lemma 8 (Adaptive Decision-Tree Indistinguishability of $\mathbf{U}$ and $\widetilde{\nu}_1$).**
> Let $\mathcal{T}$ be any deterministic binary decision tree of depth $D \le \frac{\sqrt{M}}{4}$ querying coordinates of $w \in \{0, 1\}^{2M}$, and let $U \subseteq \{0, 1\}^{2M}$ be any union of leaves of $\mathcal{T}$. Then
> $$|\widetilde{\nu}_1(U) - \mathbf{U}(U)| \le \sqrt{\frac{D^3}{M}}.$$

*Proof.* If $D = 0$, then $U \in \{\emptyset, \{0, 1\}^{2M}\}$ and $|\widetilde{\nu}_1(U) - \mathbf{U}(U)| = 0$. Assume $1 \le D \le \frac{\sqrt{M}}{4}$ (in particular $D < 2M$). Without loss of generality (by padding shorter branches with unqueried coordinates and removing redundant queries), every root-to-leaf path of $\mathcal{T}$ makes exactly $D$ queries to distinct coordinates in $[2M]$.

Lift $\mathbf{U}$ and $\widetilde{\nu}_1$ to two continuous Gaussian laws on $Z \in \mathbb{R}^{2M}$: under $\widetilde{\mathbf{U}}$, $Z \sim \mathcal{N}(0, I_{2M})$; under $\widetilde{\mu}_1$, $Z = (g, H_n g)$ with $g \sim \mathcal{N}(0, I_M)$. In both cases $\mathrm{sgn}(Z)$ has the exact discrete law ($\mathbf{U}$ and $\widetilde{\nu}_1$, respectively). Simulate $\mathcal{T}$ on $\mathrm{sgn}(Z)$ while recording the real values $V = (V_1, \dots, V_D) \in \mathbb{R}^D$, where $V_t := Z_{i_t}$ and $i_t$ is the coordinate queried at step $t$ as a deterministic function of $(\mathrm{sgn}(V_1), \dots, \mathrm{sgn}(V_{t-1}))$.

Partition $\mathbb{R}^D \setminus \{v : \exists t,\ v_t = 0\}$ into the $2^D$ open orthants $O_\sigma = \{v \in \mathbb{R}^D : \mathrm{sgn}(v_t) = \sigma_t\ \forall t\}$ ($\sigma \in \{-1, +1\}^D$). For each $\sigma$, the sign history determines a fixed tuple of $D$ distinct indices $I(\sigma) = (i_1(\sigma), \dots, i_D(\sigma))$. On $O_\sigma$, the event $V \in A \subseteq O_\sigma$ coincides identically with $Z_{I(\sigma)} \in A$ (by induction on $t = 1, \dots, D$). Hence on each $O_\sigma$:
- Under $\widetilde{\mathbf{U}}$, $V$ has density $q(v) = \prod_{t=1}^D \varphi(v_t)$, where $\varphi(u) = (2\pi)^{-1/2} e^{-u^2/2}$.
- Under $\widetilde{\mu}_1$, $V$ has density $p(v) = \phi_{\Sigma_{I(\sigma)}}(v)$, the density of $\mathcal{N}(0, \Sigma_{I(\sigma)})$, where $\Sigma_{I(\sigma)} = I_D + E_{I(\sigma)}$ and $E_{I(\sigma)}$ has nonzero entries only between $x$-queries ($S \subseteq [M]$) and $y$-queries ($T \subseteq [M]$), each of magnitude $1/\sqrt{M}$.

Since $|S| + |T| = D \le \frac{\sqrt{M}}{4}$, the operator norm of $E_{I(\sigma)}$ satisfies
$$\|E_{I(\sigma)}\|_{\mathrm{op}}^2 \le \|E_{I(\sigma)}\|_F^2 = \frac{2|S||T|}{M} \le \frac{D^2}{2M} \le \frac{1}{32} < \frac{1}{4},$$
so every eigenvalue of $\Sigma_{I(\sigma)}$ (and of every leading principal submatrix $\Sigma_{t-1} = \Sigma_{I_{<t}(\sigma)}$) lies in $(\frac{1}{2}, \frac{3}{2})$, whence $\Sigma_{t-1}$ is strictly positive definite and $\Sigma_{t-1}^{-1} \preceq 2 I_{t-1}$. In particular, on each of the finitely many orthants $O_\sigma$, $p(v)\ln(p(v)/q(v))$ is a quadratic polynomial times a non-degenerate Gaussian density, so $p\ln(p/q) \in L^1(\mathbb{R}^D)$.

Crucially, for any fixed $v_{<t}$ with nonzero entries, the sign prefix $\sigma_{<t} = \mathrm{sgn}(v_{<t})$ fixes both $I_{<t}$ and the next query index $i_t$ independently of the sign of $v_t$. By backward induction from $t = D$ down to $1$, the conditional density $p_t(v_t \mid v_{<t})$ of $V_t$ given $V_{<t} = v_{<t}$ under $p$ is the exact conditional Gaussian $\mathcal{N}(\mu_t, \sigma_t^2)$ of $Z_{i_t}$ given $Z_{I_{<t}} = v_{<t}$, where (letting $u_t \in \mathbb{R}^{t-1}$ be the covariance vector between $Z_{i_t}$ and $Z_{I_{<t}}$)
$$\mu_t = u_t^T \Sigma_{t-1}^{-1} v_{<t}, \qquad \sigma_t^2 = 1 - \delta_t, \qquad \delta_t := u_t^T \Sigma_{t-1}^{-1} u_t.$$
Each entry of $u_t$ is either $0$ or $\pm 1/\sqrt{M}$, so $\|u_t\|_2^2 \le (t - 1)/M$. Since $\Sigma_{t-1}^{-1} \preceq 2 I_{t-1}$,
$$0 \le \delta_t \le 2\|u_t\|_2^2 \le \frac{2(t - 1)}{M} \le \frac{2D}{M} \le \frac{1}{2\sqrt{M}} \le \frac{1}{2}.$$
By Cauchy–Schwarz for the positive-definite bilinear form $\Sigma_{t-1}^{-1}$,
$$\mu_t^2 = (u_t^T \Sigma_{t-1}^{-1} v_{<t})^2 \le (u_t^T \Sigma_{t-1}^{-1} u_t)(v_{<t}^T \Sigma_{t-1}^{-1} v_{<t}) \le \frac{2(t - 1)}{M}\cdot 2\|v_{<t}\|_2^2 = \frac{4(t - 1)}{M}\|v_{<t}\|_2^2.$$
Let $A_t := \mathbb{E}_p[\|V_{\le t}\|_2^2]$ ($A_0 = 0$). Since $\mathbb{E}_p[V_t^2 \mid V_{<t}] = \sigma_t^2 + \mu_t^2 \le 1 + \frac{4(t-1)}{M}\|V_{<t}\|_2^2$, taking expectations gives $A_t \le (1 + \frac{4(t-1)}{M})A_{t-1} + 1$. Inducting on $t$ yields
$$A_t \le t \prod_{s=1}^t \left(1 + \frac{4(s - 1)}{M}\right) \le t \exp\!\left(\frac{2t(t-1)}{M}\right) \le t \exp\!\left(\frac{2D^2}{M}\right) \le t e^{1/8} < 2t$$
for all $t \le D$ (since $e^{1/8} < 1 + \frac{1}{8} + \frac{1}{128}\cdot\frac{24}{23} < 2$).

By the chain rule for KL divergence and the exact formula for 1D Gaussians,
$$D_{\mathrm{KL}}(p \,\|\, q) = \sum_{t=1}^D \mathbb{E}_p\!\left[D_{\mathrm{KL}}\big(\mathcal{N}(\mu_t, \sigma_t^2) \,\|\, \mathcal{N}(0, 1)\big)\right] = \sum_{t=1}^D \mathbb{E}_p\!\left[\frac{1}{2}\mu_t^2 + \frac{1}{2}\big(-\delta_t - \ln(1 - \delta_t)\big)\right].$$
For $0 \le \delta_t \le \frac{1}{2}$, $-\delta_t - \ln(1 - \delta_t) = \sum_{k=2}^\infty \frac{\delta_t^k}{k} \le \frac{\delta_t^2}{2}\sum_{j=0}^\infty 2^{-j} = \delta_t^2$. Thus
$$D_{\mathrm{KL}}(p \,\|\, q) \le \sum_{t=1}^D \left(\frac{2(t - 1)}{M} A_{t-1} + \frac{1}{2}\left(\frac{2(t - 1)}{M}\right)^2\right) \le \sum_{t=1}^D \left(\frac{4(t - 1)^2}{M} + \frac{2(t - 1)^2}{M^2}\right) \le \frac{6}{M} \sum_{t=1}^D (t - 1)^2 < \frac{2D^3}{M},$$
using $\sum_{t=1}^D (t - 1)^2 = \frac{(D-1)D(2D-1)}{6} < \frac{D^3}{3}$. Since membership $w \in U$ is a deterministic function of $\mathrm{sgn}(V)$ (hence of $V$), the data processing inequality and Fact 2 give
$$|\widetilde{\nu}_1(U) - \mathbf{U}(U)| \le \mathrm{TV}(p, q) \le \sqrt{\frac{1}{2} D_{\mathrm{KL}}(p \,\|\, q)} \le \sqrt{\frac{D^3}{M}}. \qquad \square$$

---

## 7. Proofs of Theorems 1 and 2

*Proof of Theorem 1.* Part (1) ($Q_2(f_n) \le 6$ for all $n \ge 1$) is Proposition 1.

For Part (2), fix $n \ge 18$ ($M = 2^n \ge 262{,}144$) and let $A$ be any $T$-query quantum algorithm that is weakly $\frac{2}{3}$-exact for $f_n$ with respect to $\mu_n = \frac{1}{2}\mu_{n, 0} + \frac{1}{2}\mu_{n, 1}$. Set
$$Z_0 := \{w \in \{0, 1\}^N : P_A(w) = 0\}, \qquad Z_1 := \{w \in \{0, 1\}^N : P_A(w) = 1\}.$$
By weak $\frac{2}{3}$-exactness, $\frac{1}{2}\mu_{n, 0}(Z_0) + \frac{1}{2}\mu_{n, 1}(Z_1) \ge \frac{2}{3}$, so $\mu_{n, 0}(Z_0) + \mu_{n, 1}(Z_1) \ge \frac{4}{3}$. Since $Z_0 \cap Z_1 = \emptyset$, $\mu_{n, 1}(Z_1) \le 1 - \mu_{n, 1}(Z_0)$, whence
$$\mu_{n, 0}(Z_0) - \mu_{n, 1}(Z_0) \ge \frac{1}{3}.$$
Applying Fact 1 to $\mu_{n, 0} = \mathbf{U}|_{D_{n,0}}$ and $\mu_{n, 1} = \widetilde{\nu}_1|_{D_{n,1}}$ with Lemmas 2 and 4 gives
$$\mathbf{U}(Z_0) - \widetilde{\nu}_1(Z_0) \ge \frac{1}{3} - \delta_0 - \delta_1 \ge \frac{1}{3} - \frac{16 + 6656}{M} = \frac{1}{3} - \frac{6672}{M}.$$
In particular, $T = 0$ is impossible (a constant $P_A$ has either $Z_0 = \emptyset$ or $Z_0 = \{0, 1\}^N$, giving $\mathbf{U}(Z_0) - \widetilde{\nu}_1(Z_0) = 0 < \frac{1}{3} - \frac{6672}{2^{18}}$), so $T \ge 1$.

By Lemma 0, $P_A(w)$ equals a real multilinear polynomial $q(X, Y)$ of degree $d \le 2T$ on $\{-1, +1\}^{2M}$. Apply Theorem A to $q$ with $\varepsilon = \frac{1}{10}$ to obtain a deterministic binary decision tree $\mathcal{T}$ of depth $D \le D(2T, \frac{1}{10})$ and a union of identically-zero leaves $U \subseteq Z_0$ such that $\mathbf{U}(Z_0 \setminus U) \le \frac{1}{10}$. Because $U \subseteq Z_0$ holds **pointwise** on $\{0, 1\}^N$, we have $\widetilde{\nu}_1(U) \le \widetilde{\nu}_1(Z_0)$, and hence
$$\mathbf{U}(U) - \widetilde{\nu}_1(U) \ge \mathbf{U}(Z_0) - \frac{1}{10} - \widetilde{\nu}_1(Z_0) \ge \frac{7}{30} - \frac{6672}{M} > \frac{1}{5},$$
where the strict inequality holds for all $n \ge 18$ since $\frac{7}{30} - \frac{1}{5} = \frac{1}{30}$ and $30 \times 6672 = 200{,}160 < 262{,}144 = 2^{18} \le M$.

If $D \le (M/25)^{1/3}$, then since $M \ge 7 \implies (M/25)^{1/3} \le \sqrt{M}/4$ (as $4096 \le 625 \cdot 7$), Lemma 8 applies to $\mathcal{T}$ and yields
$$\mathbf{U}(U) - \widetilde{\nu}_1(U) \le \sqrt{\frac{D^3}{M}} \le \frac{1}{5},$$
a contradiction. Therefore we must have
$$D\!\left(2T, \frac{1}{10}\right) > \left(\frac{M}{25}\right)^{1/3} = \left(\frac{2^n}{25}\right)^{1/3}. \tag{$\star$}$$
Substituting $D(2T, \frac{1}{10}) < 100^{4 \cdot 2^{2T}}$ from Theorem A into $(\star)$ gives $100^{12 \cdot 2^{2T}} > 2^n / 25$. Using $100^3 = 1{,}000{,}000 < 2^{20}$ (so $12\log_2(100) < 80$) and $25 < 2^5$, we obtain
$$80 \cdot 2^{2T} > n - 5 \implies T > \frac{1}{2}\log_2\!\left(\frac{n - 5}{80}\right).$$
For $n \ge 327{,}686$, $(n - 5)/80 > 4096 = 2^{12}$, so $T > 6$, hence $Q_{WE}^{\mu_n}(f_n) \ge 7 > 6 \ge Q_2(f_n)$. Since $N = 2^{n+1}$, $Q_{WE}^{\mu_n}(f_n) = \Omega(\log \log N)$ while $Q_2(f_n) \le 6$. $\square$

*Proof of Theorem 2.* By Meka, Nguyen, and Vu (*Theory of Computing* 12(11), 2016, Theorem 1.6; `arXiv:1507.00829v4`), there is an absolute constant $B > 0$ such that any degree-$k$ multilinear polynomial $P$ on $\{-1, +1\}^N$ containing $r \ge 2$ pairwise disjoint degree-$k$ monomials with coefficients of absolute value $\ge 1$ satisfies $\Pr_{\mathbf{U}}[|P(z)| \le \frac{1}{2}] \le B k^{4/3} \sqrt{\log r} \cdot r^{-1/(4k+1)}$. Rescaling any degree-$k$ polynomial with $r$ nonzero disjoint degree-$k$ monomials by $\max_{j \in [r]} |a_{S_j}|^{-1}$ preserves $\{P = 0\}$ and makes all $r$ coefficients at least $1$ in magnitude, so $\Pr_{\mathbf{U}}[P(z) = 0] \le B k^{4/3}\sqrt{\log r} \cdot r^{-1/(4k+1)}$. Choosing $r_k(\frac{1}{10}) = \lceil (C k)^{10k} \rceil$ for a sufficiently large absolute constant $C$ makes $r_k^{1/(4k+1)} \ge (Ck)^2$ and hence $\Pr_{\mathbf{U}}[P(z) = 0] \le \frac{1}{10}$ for all $k \ge 1$. Theorem A then gives $D(2T, \frac{1}{10}) \le \sum_{k=1}^{2T} k (Ck)^{10k} \le (C' T)^{20 T}$ for an absolute constant $C'$. Substituting into $(\star)$ yields $(C' T)^{20 T} > (2^n / 25)^{1/3}$, so $T \log T = \Omega(n)$, i.e., $Q_{WE}^{\mu_n}(f_n) = \Omega(n / \log n) = \Omega(\log N / \log \log N)$. $\square$

---

## 8. Remarks

1. **Why Simon's problem does not refute the weak principle:** de Graaf–de Wolf (Theorem 2) refuted the *strong* principle using Simon's problem because $Q_{SE}^\mu$ requires $P_A(w) \in \{0, 1\}$ on all of $\{0, 1\}^N$ (including outside the promise), reducing to total exact quantum complexity $Q_E(g)$. For $Q_{WE}^\mu$, exactness is required only on $\frac{2}{3}$ of $\mu$ (inside the promise); by Brassard–Høyer (ISTCS 1997), $Q_E(\mathrm{Simon}) = O(n)$, so $Q_{WE}^\mu(\mathrm{Simon}) \le Q_E(\mathrm{Simon}) = O(n) = O(Q_2(\mathrm{Simon}))$.
2. **Comparison with order-finding:** de Graaf–de Wolf (§5) suggested order-finding ($Q_2 = O(\log N)$) as a candidate counterexample. Using Forrelation instead gives $Q_2(f_n) \le 6$ (constant), which cleanly falls below both our self-contained $\Omega(\log \log N)$ bound and the $\Omega(\log N / \log \log N)$ bound of Theorem 2.
3. **Mechanical verification:** Running `.venv/bin/python -B -W error -u targets/degraaf-dewolf-0109070-weak-quantum-yao/verify.py` verifies with exact `int`/`Fraction` arithmetic (zero floats): exact unitary simulation of $A_0$ over $\mathbb{Q}(\sqrt{2})$ on all $272$ inputs for $n \in \{1, 2\}$ (confirming $P_{A_0}(w) = \Phi(X, Y)^2$ and $\mathbb{E}_{\mathbf{U}}[\Phi^2] = 1/M$), exact thresholds of $A_3$, Hadamard character sums and Price's PDE polynomial identity, Sperner's binomial bound for $r \le 200$, exhaustive finite checks of Lemmas 6–7 and Theorem A, exact Schur complement bounds for covariance matrices at $n \in \{4, 6\}$, and every explicit numerical inequality in the proof.
