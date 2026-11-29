# Asymptotic Resolution of `pr:kmd-pos` and Monoid-Conductor Bound for `pr:kmd-holes` via Weyl-Integral Saddle-Point Analysis

---

## 1. Primary Source, Exact Problem Statements, Prior Art, and Main Results

### 1.1 Exact Primary-Source Statements

- **Primary source:** Peter Bürgisser and Christian Ikenmeyer, *"Fundamental invariants of orbit closures"*, `arXiv:1511.02927v1` (identical to `v2`; published in *J. Algebra* **477** (2017), 390–434, where Section 4.4 is renumbered Section 5 and Problems `pr:kmd-pos` and `pr:kmd-holes` are Problems 5.17 and 5.19).
- **Verbatim definitions and problems** (`tools/.arxiv_cache/eprint/1511.02927/main.tex`, Section 4.4, lines 2022–2030 and 2375–2395):

> $$\dim \mathcal{O}(\otimes^3 \mathbb{C}^m)^{\mathrm{SL}_m^3}_{m\delta} = k_m(\delta),$$
> where $k_m(\delta) := k(m \times \delta, m \times \delta, m \times \delta)$ is the *Kronecker coefficient* assigned to three partitions of the same rectangular shape $m \times \delta := (\delta, \dots, \delta)$ ($m$ times). We therefore obtain that
> $$\mathcal{E}'(m) = \{ \delta \in \mathbb{N} \mid k_m(\delta) > 0 \} \quad \text{if } m > 2,$$
> and its minimal positive element is $e'(m)$.

> **Problem (`pr:kmd-pos`, line 2375):** *How close is $e'(m)$ to $\sqrt{m}$ if $m$ is not a square?*
>
> **Remark (lines 2379–2388):** *We note that $e'(m) = \lceil \sqrt{m} \rceil$ is false for $m=7$, which is the only counterexample for $m \le 16$. We have $e'(7) = 4$.*
>
> **Problem (`pr:kmd-holes`, line 2390):** *Do we have $\mathcal{E}'(m) = \{0\} \cup (e(m) + \mathbb{N})$ if $m > 2$? In other words, are $1, 2, \dots, e(m) - 1$ the only possible gaps? (We have verified this for $m \le 12$.)*

*(Typographical note: In lines 2392–2393 of `1511.02927/main.tex`, `e(m)` is a slip for `e'(m)`, since $\mathcal{E}'(3) = \{0, 2, 3, 4, \dots\}$ has minimal positive element $e'(3) = 2$ and single gap $1$.)*

### 1.2 Prior Art (Explicitly Credited)

We explicitly acknowledge all known prior results through 2026 and claim none of them as new:

1. **Lower bound $e'(m) \ge \lceil\sqrt{m}\rceil$ and monoid property:** Proved in Bürgisser–Ikenmeyer (`1511.02927` §4.4, Theorem `pro:km`; semigroup property from Christandl–Harrow–Mitchison, *Comm. Math. Phys.* 270 (2007), 575–585).
2. **Unconditional linear upper bound $e'(m) \le m$:** Follows from $k_m(m) = g(m \times m, m \times m, m \times m) \ge 1$ for every $m \ge 1$, proved by Bessenrodt–Behns (*J. Algebra* **280** (2004), Thm. 3.1 / Cor. 3.2; see also Amanov–Yeliussizov, `arXiv:2202.11059` / *IMRN* 2023, Thm. 1.1(i)). Prior to the present work, **no unconditional $o(m)$ (let alone $O(\sqrt{m})$ or $(1+o(1))\sqrt{m}$) upper bound on $e'(m)$ was known**.
3. **Mirror symmetry $k_m(\delta) = k_{\delta^2 - m}(\delta)$ ($0 \le m \le \delta^2$):** Follows from the rectangular complementation identity of Vallejo (*Electron. J. Combin.* 16 (2009), N22) and Ikenmeyer (PhD diss., 2012/2013, Cor. 4.4.15; `1511.02927` eq. (4.10)), and was stated explicitly for $k_m(\delta)$ by Li–Zhang–Xia (`arXiv:2111.07343` / *Linear Algebra Appl.* 2025, Thm. 3.1(2)) and Amanov–Yeliussizov (`arXiv:2202.11059` / *IMRN* 2023, Thm. 5.1(ii); `arXiv:2312.17054` / *Math. Z.* 2025, Lem. 3.3).
4. **Infinite family $e'(\delta^2 - 2) \ge \delta + 1$ for odd $\delta \ge 3$:** Published in Amanov–Yeliussizov (`arXiv:2202.11059` / *IMRN* 2023, Intro p. 3 & §5 p. 22) via $k_{\delta^2 - 2}(\delta) = k_2(\delta) = 0$.
5. **Conditional and small-range positivity:** Amanov–Yeliussizov (`2202.11059` Thm. 8.1) showed that the 3D Alon–Tarsi conjecture $\mathrm{AT}_3(\delta) \neq 0$ (even $\delta$) implies $k_m(\delta) > 0$ for all $m \le \delta^2$ (for even $\delta$ only); unconditionally, they established $k_m(\delta) > 0$ for even $\delta$ with $m \le \max(4, \sqrt{\delta}/2 - 1)$ and mirrors (`2202.11059` Thm. 8.12; `2312.17054` Thm. 1.11), and Li–Zhang–Xia (`2111.07343` Thm. 3.1) covered $m \in \{1, 3, \delta, \delta^2 - \delta, \delta^2 - 3, \delta^2 - 1, \delta^2\}$.

### 1.3 Main Theorems Proved Here

We resolve `pr:kmd-pos` asymptotically to within an additive $O(m^{1/3})$ term — establishing the first unconditional $O(\sqrt{m})$ and $(1+o(1))\sqrt{m}$ bounds on $e'(m)$ without any Alon–Tarsi assumption and uniformly for both even and odd $\delta$ — and deduce a matching monoid-conductor bound confining all possible holes of $\mathcal{E}'(m)$ in `pr:kmd-holes` to an $O(m^{1/3})$-wide initial window.

**Theorem 1 (Real-Torus Positivity; Zero Complex Contour Deformation).**
*There exist absolute constants $\delta_1 \in \mathbb{N}$ and $c_1 > 0$ such that for every integer $\delta \ge \delta_1$ (even or odd) and every integer $m$ satisfying $\left|m - \frac{\delta^2}{2}\right| \le c_1 \delta^{3/2}$, we have $k_m(\delta) > 0$.*

**Corollary 1 (Unconditional $\Theta(\sqrt{m})$ Bound for `pr:kmd-pos`).**
*There exists $m_1 \in \mathbb{N}$ such that for every integer $m \ge m_1$, $k_m(\lceil\sqrt{2m}\rceil) > 0$, and hence*
$$\lceil\sqrt{m}\rceil \le e'(m) \le \lceil\sqrt{2m}\rceil.$$

**Theorem 2 (Steepest-Descent Positivity Across the Interior Band).**
*There exist absolute constants $C_0 \ge 1$ and $\delta_2 \in \mathbb{N}$ such that for every integer $\delta \ge \delta_2$ (even or odd) and every integer $m$ satisfying*
$$C_0 \delta^{5/3} \le m \le \delta^2 - C_0 \delta^{5/3},$$
*we have $k_m(\delta) > 0$.*

**Corollary 2 (Asymptotic `pr:kmd-pos` and Monoid Conductor for `pr:kmd-holes`).**
*Let $C_0 \ge 1$ and $\delta_2 \in \mathbb{N}$ be as in Theorem 2, and set $m_2 := \max(\delta_2^2,\; (7C_0)^6)$ and $\delta_*(m) := \lceil\sqrt{m}\rceil + C_0 \lceil m^{1/3}\rceil$. Then for every integer $m \ge m_2$:*
1. *(Asymptotic `pr:kmd-pos`)* $\lceil\sqrt{m}\rceil \le e'(m) \le \delta_*(m) \le \sqrt{m} + C_0 m^{1/3} + C_0 + 1$, so $e'(m) = \sqrt{m} + O(m^{1/3}) = (1 + o(1))\sqrt{m}$.
2. *(Monoid conductor for `pr:kmd-holes`)* Every integer $\delta \ge \delta_*(m)$ belongs to $\mathcal{E}'(m)$, i.e.,
   $$\{\delta \in \mathbb{Z} : \delta \ge \delta_*(m)\} \subseteq \mathcal{E}'(m).$$
   In particular, $\mathcal{E}'(m)$ has **no gaps** above $\sqrt{m} + C_0 m^{1/3} + C_0 + 1$.

> **Explicit Scope & What Remains Open:** Theorems 1–2 and Corollaries 1–2 prove $e'(m) = \sqrt{m} + O(m^{1/3})$ and show that $\mathcal{E}'(m)$ contains all integers $\delta \ge \sqrt{m} + O(m^{1/3})$ for all sufficiently large $m$. They do **not** settle positivity in the boundary strips $3 \le m < C_0\delta^{5/3}$ and $\delta^2 - C_0\delta^{5/3} < m \le \delta^2 - 3$ (where the genuine odd-$\delta$ zeros $m \in \{2, \delta^2 - 2\}$ reside), nor the conjectured exact formula $e'(m) = \lceil\sqrt{m}\rceil + \mathbf{1}_{m = \delta^2-2,\; \delta\text{ odd}}$ (`2202.11059`), nor the complete absence of gaps inside the $O(m^{1/3})$-wide window $[e'(m) + 1,\; \delta_*(m) - 1]$ (`pr:kmd-holes` in full).

---

## 2. Exact Weyl Integral Representation and Analytic Preliminaries

Throughout, fix $\delta \ge 2$ and an integer $m \in \{1, \dots, \delta^2 - 1\}$. Set
$$p := \frac{m}{\delta^2} \in (0, 1), \qquad q := 1 - p = \frac{\delta^2 - m}{\delta^2}, \qquad u := \frac{p}{q} > 0, \qquad H(p) := -p\log p - q\log q > 0.$$
Write $\mathbb{T} := \mathbb{R}/2\pi\mathbb{Z}$ with distance $|x|_{\mathbb{T}} := \min_{n \in \mathbb{Z}} |x - 2\pi n| \in [0, \pi]$, and $\Delta(x) := \prod_{1 \le a < b \le \delta} (x_b - x_a)$.

### Lemma 2.1 (Exterior-Power Realization and Exact Weyl Integral)

For every $\delta \ge 1$ and $0 \le m \le \delta^2$,
$$k_m(\delta) = \dim\!\left(\bigwedge^{m\delta} \left(\mathbb{C}^\delta \otimes \mathbb{C}^\delta \otimes \mathbb{C}^\delta\right)\right)^{\mathrm{SL}_\delta^3},$$
and for $1 \le m \le \delta^2 - 1$,
$$k_m(\delta) = \frac{e^{\delta^3 H(p)}}{(\delta!)^3} \int_{[-\pi,\pi]^{3\delta}} |\Delta(e^{it})\Delta(e^{iu})\Delta(e^{iv})|^2 \prod_{j,k,\ell=1}^\delta F_p(t_j + u_k + v_\ell)\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}, \tag{2.1}$$
where $F_p(z) := q e^{-ipz} + p e^{iqz} = e^{-ipz}(q + p e^{iz})$.

**Proof.** Let $N := m\delta$ and $V := \mathbb{C}^\delta \otimes \mathbb{C}^\delta \otimes \mathbb{C}^\delta$. As a $\mathrm{GL}_\delta(\mathbb{C})^3$-module, $\bigwedge^N V \cong \big(\mathrm{sgn}_N \otimes ((\mathbb{C}^\delta)^{\otimes N})^{\boxtimes 3}\big)^{S_N}$. By Schur–Weyl duality, $(\mathbb{C}^\delta)^{\otimes N} \cong \bigoplus_{\lambda \vdash N,\, \ell(\lambda) \le \delta} \mathbb{S}_\lambda(\mathbb{C}^\delta) \otimes [\lambda]$, so
$$\bigwedge^N V \cong \bigoplus_{\substack{\lambda, \mu, \nu \vdash N \\ \ell(\lambda), \ell(\mu), \ell(\nu) \le \delta}} \left(\mathbb{S}_\lambda(\mathbb{C}^\delta) \boxtimes \mathbb{S}_\mu(\mathbb{C}^\delta) \boxtimes \mathbb{S}_\nu(\mathbb{C}^\delta)\right)^{\oplus \dim([\lambda]\otimes[\mu]\otimes[\nu]\otimes\mathrm{sgn}_N)^{S_N}}.$$
An irreducible polynomial $\mathrm{GL}_\delta(\mathbb{C})$-module $\mathbb{S}_\lambda(\mathbb{C}^\delta)$ of homogeneous degree $N = m\delta$ is trivial upon restriction to $\mathrm{SL}_\delta(\mathbb{C})$ if and only if $\lambda = \delta \times m = (m, \dots, m)$, in which case $\mathbb{S}_{\delta\times m}(\mathbb{C}^\delta) = \det^{\otimes m}$. Since $[\lambda]\otimes\mathrm{sgn}_N \cong [\lambda']$ and $\mathrm{sgn}_N^{\otimes 2} \cong \mathrm{triv}$, the multiplicity of $(\det^{\otimes m})^{\boxtimes 3}$ in $\bigwedge^N V$ is
$$\dim\!\left([\delta\times m]\otimes[\delta\times m]\otimes[\delta\times m]\otimes\mathrm{sgn}_N\right)^{S_N} = g(\delta\times m,\; \delta\times m,\; m\times\delta) = g(m\times\delta,\; m\times\delta,\; m\times\delta) = k_m(\delta).$$
In terms of characters on diagonal matrices $(x, y, z) \in (\mathbb{C}^*)^{3\delta}$, $\mathrm{ch}(\bigwedge^\bullet V)(x,y,z) = \prod_{j,k,\ell=1}^\delta (1 + x_j y_k z_\ell) = \sum_{\lambda,\mu,\nu} c_{\lambda,\mu,\nu}\, s_\lambda(x) s_\mu(y) s_\nu(z)$, where $c_{\delta\times m, \delta\times m, \delta\times m} = k_m(\delta)$ and $s_{\delta\times m}(x) = (x_1\cdots x_\delta)^m$.

By the Weyl character formula $s_\lambda(x)\Delta(x) = \sum_{\pi \in S_\delta}\mathrm{sgn}(\pi)\prod_{j=1}^\delta x_{\pi(j)}^{\lambda_j + \delta - j}$, the alternating Laurent polynomials $s_\lambda(x)\Delta(x)$ for distinct partitions $\lambda$ with $\ell(\lambda) \le \delta$ have pairwise disjoint monomial supports; therefore, taking constant terms on $(\mathbb{C}^*)^\delta$ gives the exact orthogonality relation
$$\frac{1}{\delta!}\,\mathrm{CT}_x\!\left[\Delta(x)\Delta(x^{-1}) s_\lambda(x) s_\mu(x^{-1})\right] = \delta_{\lambda,\mu}.$$
Applying this in $x, y, z$ yields the exact Laurent constant-term identity
$$k_m(\delta) = \frac{1}{(\delta!)^3}\,\mathrm{CT}_{x,y,z}\!\left[\Delta(x)\Delta(x^{-1})\Delta(y)\Delta(y^{-1})\Delta(z)\Delta(z^{-1})(x_1\cdots x_\delta y_1\cdots y_\delta z_1\cdots z_\delta)^{-m} \prod_{j,k,\ell=1}^\delta (1 + x_j y_k z_\ell)\right]. \tag{2.2}$$
Replacing $(x, y, z)$ by $(r x, r y, r z)$ with $r := u^{1/3} > 0$ leaves $\mathrm{CT}_{x,y,z}$ and $\Delta(x)\Delta(x^{-1})$ unchanged, sends $x_j y_k z_\ell \mapsto u x_j y_k z_\ell$, and multiplies $(x_1\cdots z_\delta)^{-m}$ by $r^{-3m\delta} = u^{-m\delta}$. Since $1 + u = 1/q$, we have
$$u^{-m\delta}(1+u)^{\delta^3} = \left(\frac{p}{q}\right)^{-p\delta^3} q^{-\delta^3} = p^{-p\delta^3} q^{-q\delta^3} = e^{\delta^3 H(p)}$$
and $\frac{1 + u x_j y_k z_\ell}{1 + u} = q + p x_j y_k z_\ell$. Evaluating $\mathrm{CT}_{x,y,z}$ by integration over $x_j = e^{it_j}, y_k = e^{iu_k}, z_\ell = e^{iv_\ell}$ on $[-\pi,\pi]^{3\delta}$, where $\Delta(e^{it})\Delta(e^{-it}) = |\Delta(e^{it})|^2$ and $e^{-im(\sum t_j + \sum u_k + \sum v_\ell)} = \prod_{j,k,\ell=1}^\delta e^{-ip(t_j + u_k + v_\ell)}$ (since $m = p\delta^2$), gives (2.1). $\square$

*(Remark: Setting $x \mapsto x^{-1}, y \mapsto y^{-1}, z \mapsto z^{-1}$ in (2.1) conjugates $F_p$ to $F_{1-p}$, immediately recovering the known mirror symmetry $k_{\delta^2-m}(\delta) = k_m(\delta)$ since $k_m(\delta) \in \mathbb{R}$.)*

---

### Lemma 2.2 (Uniform Analytic Bounds and Identities for $F_p$)

For every $p \in (0, 1)$, $q = 1 - p$, and $z = \tau + i\tilde{\eta} \in \mathbb{C}$:
1. **Exact modulus identity:**
   $$|F_p(\tau + i\tilde{\eta})|^2 = \left(q e^{p\tilde{\eta}} + p e^{-q\tilde{\eta}}\right)^2 - 4pq e^{(p-q)\tilde{\eta}}\sin^2\!\left(\frac{\tau}{2}\right). \tag{2.3}$$
   In particular, for $\tilde{\eta} = 0$, $|F_p(\tau)|^2 = 1 - 4pq\sin^2(\tau/2) \le e^{-4pq\sin^2(\tau/2)}$; and for every $|\tilde{\eta}| \le \frac{1}{4}$ and all $\tau \in \mathbb{R}$,
   $$|F_p(\tau + i\tilde{\eta})|^2 \le \exp\!\left(2pq\tilde{\eta}^2 - pq\sin^2(\tau/2)\right). \tag{2.4}$$
2. **Exact real phase derivative:** On $|\tau| < \pi$, writing $\phi_p(\tau) := \mathrm{arg}\,F_p(\tau) = \arctan((2p-1)\tan\frac{\tau}{2}) - \frac{2p-1}{2}\tau$ (principal branch with $\phi_p(0) = 0$),
   $$\phi'_p(\tau) = 2pq(2p-1)\,\frac{\sin^2(\tau/2)}{1 - 4pq\sin^2(\tau/2)}. \tag{2.5}$$
3. **Uniform holomorphic derivatives on $|z| \le \frac{1}{4}$:** The principal branch $\log F_p(z)$ (with $\log F_p(0) = 0$) is holomorphic on $|z| \le \frac{1}{2}$, satisfies
   $$\frac{d}{dz}\log F_p(z) = ipq\,\frac{e^{iz} - 1}{q + p e^{iz}}, \tag{2.6}$$
   and for every integer $r \ge 2$ and every $|z| \le \frac{1}{4}$,
   $$\left|\frac{d^r}{dz^r}\log F_p(z)\right| \le 2\cdot 4^{r-1}(r-1)!\,pq. \tag{2.7}$$
   Its Taylor expansion at $z = 0$ is
   $$\log F_p(z) = -\frac{pq}{2}z^2 - \frac{i}{6}pq(1-2p)z^3 + \frac{1}{24}pq(1-6pq)z^4 + R_5(z), \tag{2.8}$$
   where on $|z| \le \frac{1}{4}$ we have $|R_5(z)| \le 512\,pq|z|^5$, $|R'_5(z)| \le 2048\,pq|z|^4$, and for $E_3(z) := \log F_p(z) + \frac{pq}{2}z^2$, $|E'_3(z)| \le 32\,pq|z|^2$ and $|E''_3(z)| \le 64\,pq|z|$.

**Proof.**
1. Expanding $|q e^{p\tilde{\eta} - ip\tau} + p e^{-q\tilde{\eta} + iq\tau}|^2 = q^2 e^{2p\tilde{\eta}} + p^2 e^{-2q\tilde{\eta}} + 2pq e^{(p-q)\tilde{\eta}}\cos\tau$ and substituting $\cos\tau = 1 - 2\sin^2(\tau/2)$ gives (2.3). For $|x| \le \frac{1}{4}$, the power series $q e^{px} + p e^{-qx} = 1 + \sum_{n=2}^\infty \frac{qp^n + p(-q)^n}{n!}x^n$ satisfies $|qp^n + p(-q)^n| \le pq$, so $q e^{px} + p e^{-qx} \le 1 + pq x^2\sum_{n=2}^\infty \frac{1}{n! 4^{n-2}} < 1 + pq x^2 \le e^{pq x^2}$. Moreover $e^{(p-q)\tilde{\eta}} \ge e^{-1/4} > \frac{3}{4}$ and $e^{-2pq\tilde{\eta}^2} \ge e^{-1/32} > \frac{1}{2}$, so from (2.3) and $1 - t \le e^{-t}$,
   $$|F_p(\tau + i\tilde{\eta})|^2 \le e^{2pq\tilde{\eta}^2}\left(1 - 4pq \cdot \frac{3}{4} \cdot \frac{1}{2}\sin^2(\tau/2)\right) \le \exp\!\left(2pq\tilde{\eta}^2 - pq\sin^2(\tau/2)\right).$$
2. Note $F_p(\tau) = e^{i(q-p)\tau/2}\left(\cos\frac{\tau}{2} + i(2p-1)\sin\frac{\tau}{2}\right)$, whose argument on $|\tau| < \pi$ is $\phi_p(\tau) = \arctan((2p-1)\tan\frac{\tau}{2}) - \frac{2p-1}{2}\tau$. Differentiating with $y := \tan(\tau/2)$ and $1 - (2p-1)^2 = 4pq$ gives
   $$\phi'_p(\tau) = \frac{2p-1}{2}\left(\frac{1 + y^2}{1 + (2p-1)^2 y^2} - 1\right) = \frac{2p-1}{2}\,\frac{4pq y^2}{1 + (1 - 4pq)y^2} = 2pq(2p-1)\,\frac{\sin^2(\tau/2)}{1 - 4pq\sin^2(\tau/2)}.$$
3. Direct differentiation of $-ipz + \log(q + p e^{iz})$ gives (2.6). On $|z| \le \frac{1}{2}$, $|e^{iz} - 1| \le \sum_{k=1}^\infty \frac{1}{2^k k!} = e^{1/2} - 1 < \frac{65}{100}$, so $|q + p e^{iz}| = |1 + p(e^{iz} - 1)| \ge 1 - \frac{65}{100} = \frac{35}{100}$ uniformly for all $p \in [0, 1]$, whence $g_p(z) := \frac{e^{iz}-1}{q+pe^{iz}}$ is holomorphic on $|z| \le \frac{1}{2}$ with $|g_p(z)| \le \frac{65}{35} < 2$. By Cauchy's integral formula on circles of radius $\frac{1}{4}$ around any point $|z| \le \frac{1}{4}$, $|g_p^{(r-1)}(z)| \le 2\cdot 4^{r-1}(r-1)!$, proving (2.7). Evaluating (2.6) and its first three derivatives at $z = 0$ yields the Bernoulli cumulants $\kappa_2 = pq$, $\kappa_3 = pq(1-2p)$, $\kappa_4 = pq(1-6pq)$, giving (2.8). Taylor's theorem with (2.7) at $r = 3$ and $r = 5$ gives $|E'_3(z)| \le \frac{64}{2!}pq|z|^2 = 32pq|z|^2$, $|E''_3(z)| \le 64pq|z|$, $|R_5(z)| \le \frac{2\cdot 4^4\cdot 4!}{5!}pq|z|^5 \le 512pq|z|^5$, and $|R'_5(z)| \le \frac{2\cdot 4^4\cdot 4!}{4!}pq|z|^4 \le 2048pq|z|^4$. $\square$

---

### Lemma 2.3 (Centered Coordinates, Traceless Mehta Integral, and GUE Fourth-Moment Bound)

Let $H_{0,r} := \{ \hat{x} \in \mathbb{R}^r : \sum_{i=1}^r \hat{x}_i = 0 \}$ equipped with $(r-1)$-dimensional Euclidean measure $d\mathcal{H}_{H_{0,r}}(\hat{x})$, and let $r \ge 1$, $a > 0$.

1. **Injective parameterization:** The map $\Psi_r : \mathbb{T} \times \{\hat{x} \in H_{0,r} : \|\hat{x}\|_\infty < \frac{\pi}{2}\} \to \mathbb{T}^r$, $(\alpha, \hat{x}) \mapsto (\alpha + \hat{x}_1, \dots, \alpha + \hat{x}_r) \pmod{2\pi}$, is injective with constant Jacobian determinant $\sqrt{r}$: $dx_1\cdots dx_r = \sqrt{r}\,d\alpha\,d\mathcal{H}_{H_{0,r}}(\hat{x})$.
2. **Exact traceless Mehta integral:**
   $$I_{\mathrm{tr}}(r, a) := \int_{H_{0,r}} \Delta(\hat{x})^2 e^{-\frac{a}{2}\|\hat{x}\|_2^2}\,d\mathcal{H}_{H_{0,r}}(\hat{x}) = a^{-\frac{r^2 - 1}{2}}(2\pi)^{\frac{r-1}{2}}\prod_{j=1}^r j! \tag{2.9}$$
   Consequently, the 3-factor Gaussian benchmark integral
   $$M(\delta, pq) := \frac{\delta^{3/2}}{(\delta!)^3 (2\pi)^{3\delta}} \cdot (2\pi)^2 \sqrt{\frac{2\pi}{pq\delta^3}} \cdot I_{\mathrm{tr}}(\delta, pq\delta^2)^3 = (2\pi)^{-\frac{3\delta}{2}+1} (pq)^{-\frac{3\delta^2-2}{2}} \delta^{-3(\delta^2-1)} \left(\prod_{j=1}^{\delta-1} j!\right)^3 \tag{2.10}$$
   satisfies, for all $\delta \ge 4$ and $pq\delta \ge 1$:
   $$M(\delta, pq) \ge \exp\!\left(-\frac{3}{2}\delta^2\log(pq\delta) - 10\delta^2\right). \tag{2.11}$$
3. **Sub-cluster Mehta ratio:** For all $\delta \ge 36$, $0 \le k_1, k_2, k_3 \le \frac{\delta}{4}$ with $k = k_1 + k_2 + k_3 \ge 1$, $r_i := \delta - k_i$, and $pq\delta \ge 1$,
   $$\frac{I_{\mathrm{tr}}(r_1, pq r_2 r_3)\, I_{\mathrm{tr}}(r_2, pq r_1 r_3)\, I_{\mathrm{tr}}(r_3, pq r_1 r_2)}{I_{\mathrm{tr}}(\delta, pq\delta^2)^3} \le (2\pi)^{-k/2} (6\,pq\delta)^{k\delta} e^{2k\delta}. \tag{2.12}$$
4. **Traceless GUE second and fourth moments:** Let $\hat{x} \in H_{0,\delta}$ be distributed with density $I_{\mathrm{tr}}(\delta, a)^{-1}\Delta(\hat{x})^2 e^{-\frac{a}{2}\|\hat{x}\|_2^2}$. Then
   $$\mathbb{E}\!\left[\sum_{j=1}^\delta \hat{x}_j^2\right] \le \frac{\delta^2}{a}, \qquad \mathbb{E}\!\left[\sum_{j=1}^\delta \hat{x}_j^4\right] \le \frac{2\delta^3 + \delta}{a^2}. \tag{2.13}$$

**Proof.**
1. Suppose $\alpha + \hat{x}_j = \alpha' + \hat{x}'_j + 2\pi n_j$ ($n_j \in \mathbb{Z}$) for all $j \in [r]$ with $\|\hat{x}\|_\infty, \|\hat{x}'\|_\infty < \frac{\pi}{2}$. Subtracting indices $j$ and $1$ gives $|2\pi(n_j - n_1)| = |(\hat{x}_j - \hat{x}_1) - (\hat{x}'_j - \hat{x}'_1)| < 2\pi$, so $n_j = n_1$ for all $j$. Summing over $j$ gives $r(\alpha - \alpha') = 2\pi r n_1$, so $\alpha \equiv \alpha' \pmod{2\pi}$ and hence $\hat{x} = \hat{x}'$. Writing $x = (\sqrt{r}\alpha)v_0 + \hat{x}$ with unit normal $v_0 = r^{-1/2}(1, \dots, 1) \perp H_{0,r}$ gives $dx = \sqrt{r}\,d\alpha\,d\mathcal{H}_{H_{0,r}}(\hat{x})$.
2. Let $H_0, \dots, H_{r-1}$ be the monic Hermite polynomials orthogonal with respect to $e^{-y^2/2}\,dy$ on $\mathbb{R}$, with $\|H_k\|_{L^2}^2 = \sqrt{2\pi}\,k!$. By row operations, $\Delta(y) = \det(H_{i-1}(y_j))_{1\le i,j\le r}$. Expanding the determinant squared and integrating term-by-term (Andréief identity) yields
   $$I_{\mathrm{full}}(r, 1) := \int_{\mathbb{R}^r} \Delta(y)^2 e^{-\frac{1}{2}\|y\|_2^2}\,dy = r!\prod_{k=0}^{r-1} \|H_k\|_{L^2}^2 = (2\pi)^{r/2}\prod_{j=1}^r j!.$$
   Scaling $x = a^{-1/2}y$ gives $I_{\mathrm{full}}(r, a) = a^{-r^2/2} I_{\mathrm{full}}(r, 1)$. On the other hand, splitting $x = \bar{x}(1,\dots,1) + \hat{x}$ gives $I_{\mathrm{full}}(r, a) = \left(\int_{\mathbb{R}} e^{-\frac{ar}{2}\bar{x}^2}\sqrt{r}\,d\bar{x}\right) I_{\mathrm{tr}}(r, a) = \sqrt{2\pi/a}\,I_{\mathrm{tr}}(r, a)$, proving (2.9). Direct substitution into $M(\delta, pq)$ gives (2.10). Using the elementary inequality $j! \ge (j/e)^j$ (from $e^j = \sum_{n\ge 0} j^n/n! \ge j^j/j!$) and $\sum_{j=1}^{\delta-1} j\log j \ge \int_1^{\delta-1} x\log x\,dx = \frac{(\delta-1)^2}{2}\log(\delta-1) - \frac{(\delta-1)^2}{4} + \frac{1}{4}$ gives $\sum_{j=1}^{\delta-1} \log(j!) \ge \frac{\delta^2}{2}\log\delta - 2\delta^2$ for all $\delta \ge 4$, whence (2.11) follows immediately from (2.10).
3. By (2.9) and $r_1 = \delta - k_1$, setting $E_1 := \frac{\delta^2 - r_1^2}{2} = k_1\delta - \frac{k_1^2}{2}$, we have
   $$\frac{I_{\mathrm{tr}}(r_1, pq r_2 r_3)}{I_{\mathrm{tr}}(\delta, pq\delta^2)} = (2\pi)^{-k_1/2}\,\left(\frac{\delta^2}{r_2 r_3}\right)^{\frac{r_1^2-1}{2}}\,\frac{(pq\delta^2)^{E_1}}{\prod_{j=r_1+1}^\delta j!}.$$
   Since $k_i/\delta \le \frac{1}{4}$, $\frac{\delta}{r_i} = (1 - k_i/\delta)^{-1} \le e^{2k_i/\delta}$, so $(\delta^2/(r_2 r_3))^{(r_1^2-1)/2} \le e^{(k_2 + k_3)\delta}$. For the factorial denominator, $\sum_{j=\delta-k_1+1}^\delta j = E_1 + \frac{k_1}{2}$ and $j! \ge (j/3)^j \ge (\frac{\delta}{6})^j$ (since $j \ge \frac{3}{4}\delta > \frac{\delta}{2}$ and $e < 3$), so
   $$\frac{(pq\delta^2)^{E_1}}{\prod_{j=r_1+1}^\delta j!} \le \frac{(pq\delta)^{E_1}\delta^{E_1}}{(\delta/6)^{E_1 + k_1/2}} = 6^{E_1 + k_1/2}\delta^{-k_1/2}(pq\delta)^{E_1} \le (6\,pq\delta)^{k_1\delta}$$
   because $pq\delta \ge 1$ (so $(pq\delta)^{E_1} \le (pq\delta)^{k_1\delta}$) and $6^{k_1/2}\delta^{-k_1/2} \le 1$ for $\delta \ge 36$. Multiplying the three cyclic factors gives (2.12).
4. Let $H$ be a $\delta \times \delta$ GUE random Hermitian matrix whose upper-triangular entries have i.i.d. $\mathcal{N}(0, \frac{1}{2})$ real and imaginary parts and diagonal entries are i.i.d. $\mathcal{N}(0, 1)$, so $\mathbb{E}[H_{ab} H_{cd}] = \delta_{ad}\delta_{bc}$. By Weyl's integration formula on Hermitian matrices, the unordered eigenvalues $(y_1, \dots, y_\delta)$ of $H$ have joint density $I_{\mathrm{full}}(\delta, 1)^{-1}\Delta(y)^2 e^{-\frac{1}{2}\|y\|_2^2}$. Decomposing $H = \bar{y}I_\delta + \hat{H}$ where $\bar{y} = \delta^{-1}\mathrm{tr}(H)$ and $\mathrm{tr}(\hat{H}) = 0$, the orthogonality $\langle I_\delta, \hat{H}\rangle_{\mathrm{HS}} = 0$ makes the Gaussian scalar $\bar{y}$ independent of the traceless Gaussian matrix $\hat{H}$, whose eigenvalues $\hat{y}_j = y_j - \bar{y}$ therefore have density $I_{\mathrm{tr}}(\delta, 1)^{-1}\Delta(\hat{y})^2 e^{-\frac{1}{2}\|\hat{y}\|_2^2}$. Since $\mathbb{E}[\bar{y}] = 0$, expanding $\mathrm{tr}(H^2) = \mathrm{tr}(\hat{H}^2) + \delta\bar{y}^2$ and $\mathrm{tr}(H^4) = \mathrm{tr}(\hat{H}^4) + 4\bar{y}\mathrm{tr}(\hat{H}^3) + 6\bar{y}^2\mathrm{tr}(\hat{H}^2) + \delta\bar{y}^4$ shows $\mathbb{E}[\mathrm{tr}(\hat{H}^2)] \le \mathbb{E}[\mathrm{tr}(H^2)]$ and $\mathbb{E}[\mathrm{tr}(\hat{H}^4)] \le \mathbb{E}[\mathrm{tr}(H^4)]$. By Wick's theorem, $\mathbb{E}[\mathrm{tr}(H^2)] = \sum_{a,b} \mathbb{E}[H_{ab}H_{ba}] = \delta^2$, and $\mathbb{E}[\mathrm{tr}(H^4)] = \sum_{a,b,c,d}\mathbb{E}[H_{ab}H_{bc}H_{cd}H_{da}]$ has three pairings (two planar giving $\delta^3$ each, one crossing giving $\delta$), so $\mathbb{E}[\mathrm{tr}(H^4)] = 2\delta^3 + \delta$. Scaling $\hat{x} = a^{-1/2}\hat{y}$ yields (2.13). $\square$

---

### Lemma 2.4 (Brascamp–Lieb Variance Inequality on Convex Chambers with Vanishing Boundary Density)

Let $\mathcal{N}_0 := \{ (\hat{t}, \hat{u}, \hat{v}, \bar{s}) \in H_{0,\delta}^3 \times \mathbb{R} : \hat{t}_1 < \dots < \hat{t}_\delta,\; \hat{u}_1 < \dots < \hat{u}_\delta,\; \hat{v}_1 < \dots < \hat{v}_\delta,\; \|\hat{t}\|_\infty, \|\hat{u}\|_\infty, \|\hat{v}\|_\infty, |\bar{s}| < R \}$ for some $R > 0$. Let $W \in C(\overline{\mathcal{N}_0}) \cap C^2(\mathcal{N}_0)$ satisfy $W > 0$ on $\mathcal{N}_0$, and let $V := -\log W$ satisfy the uniform Hessian lower bound (in the ambient $H_{0,\delta}^3 \times \mathbb{R}$ inner product)
$$\nabla^2 V(x) \succeq \kappa_0\,\mathrm{diag}\!\left(\delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^3\right) \qquad (\forall x \in \mathcal{N}_0) \tag{2.14}$$
for a constant $\kappa_0 > 0$. Let $\mu$ be the probability measure $d\mu = (\int_{\mathcal{N}_0} W)^{-1} W\,dx$ on $\mathcal{N}_0$. Then for every $f \in C^1(\overline{\mathcal{N}_0})$,
$$\mathrm{Var}_\mu(f) \le \frac{1}{\kappa_0}\,\mathbb{E}_\mu\!\left[\frac{1}{\delta^2}\!\left(\|\nabla_{\hat{t}} f\|_2^2 + \|\nabla_{\hat{u}} f\|_2^2 + \|\nabla_{\hat{v}} f\|_2^2\right) + \frac{1}{\delta^3}\!\left(\frac{\partial f}{\partial \bar{s}}\right)^2\right], \tag{2.15}$$
where $\nabla_{\hat{t}} f$ denotes the gradient inside $H_{0,\delta}$ (so $\|\nabla_{\hat{t}} f\|_2^2 \le \sum_{j=1}^\delta (\partial_{\hat{t}_j} f)^2$ when $f$ is extended smoothly to $\mathbb{R}^\delta$).

**Proof.** Fix any compact convex subset $K \Subset \mathcal{N}_0$ with smooth strictly convex boundary $\partial K$ (second fundamental form $\mathrm{II}_{\partial K} \succeq 0$). On $K$, $V \in C^\infty(\overline{K})$ (or $C^2(\overline{K})$) is uniformly strictly convex with $\nabla^2 V \succeq H_0 := \kappa_0\,\mathrm{diag}(\delta^2,\delta^2,\delta^2,\delta^3)$. Let $\mu_K$ be the normalized restriction of $e^{-V}\,dx$ to $K$, and set $g := f - \mathbb{E}_{\mu_K}[f]$. By Brascamp–Lieb (*J. Funct. Anal.* **22** (1976), Thm. 4.1) — or directly via Hörmander's $L^2$ method: letting $u \in C^2(\overline{K})$ solve the Neumann elliptic PDE $-\Delta u + \langle \nabla V, \nabla u\rangle = g$ on $K$ with $\partial_\nu u = 0$ on $\partial K$, integration by parts twice (Reilly's Bochner identity) yields
$$\int_K g^2 e^{-V} = \int_K \langle \nabla g, \nabla u\rangle e^{-V} = \int_K \left(\|\nabla^2 u\|_F^2 + \langle \nabla^2 V \nabla u, \nabla u\rangle\right) e^{-V} + \int_{\partial K} \mathrm{II}_{\partial K}(\nabla u, \nabla u) e^{-V} \ge \int_K \langle \nabla^2 V \nabla u, \nabla u\rangle e^{-V}.$$
Applying Cauchy–Schwarz to $\int_K \langle \nabla g, \nabla u\rangle e^{-V} \le \left(\int_K \langle (\nabla^2 V)^{-1}\nabla g, \nabla g\rangle e^{-V}\right)^{1/2}\left(\int_K \langle \nabla^2 V\nabla u, \nabla u\rangle e^{-V}\right)^{1/2}$ immediately yields $\mathrm{Var}_{\mu_K}(f) \le \mathbb{E}_{\mu_K}[\langle (\nabla^2 V)^{-1}\nabla f, \nabla f\rangle] \le \mathbb{E}_{\mu_K}[\langle H_0^{-1}\nabla f, \nabla f\rangle]$. Exhausting the open convex polytope $\mathcal{N}_0$ by an increasing sequence of smooth strictly convex compact domains $K_n \uparrow \mathcal{N}_0$ (e.g., sublevel sets of smooth strictly convex approximations to the Minkowski gauge of $\mathcal{N}_{0,\varepsilon}$), since $W$, $f$, and $|\nabla f|$ are bounded and continuous on $\overline{\mathcal{N}_0}$, the Dominated Convergence Theorem yields (2.15) on $\mathcal{N}_0$. $\square$

---

### Lemma 2.5 (Bad-Triple / Two-Radius Clustering Decomposition)

Fix $r \in (0, \frac{\pi}{20}]$ and $\eta_0 \in (0, \frac{1}{10}]$. Define the central neighborhood
$$\mathcal{N}(r) := \left\{ (t, u, v) \in \mathbb{T}^{3\delta} : \exists (\alpha, \beta, \gamma) \in \mathbb{T}^3,\; \hat{t}, \hat{u}, \hat{v} \in H_{0,\delta} \text{ with } t_j \equiv \alpha + \hat{t}_j,\; u_k \equiv \beta + \hat{u}_k,\; v_\ell \equiv \gamma + \hat{v}_\ell,\; \|\hat{t}\|_\infty, \|\hat{u}\|_\infty, \|\hat{v}\|_\infty, |\alpha+\beta+\gamma|_{\mathbb{T}} \le 8r \right\}.$$
Then every point $(t, u, v) \in \mathbb{T}^{3\delta} \setminus \mathcal{N}(r)$ belongs to at least one of the following two sets:
- **Subcase 2a ($\mathcal{U}_{2a}$):** At least $\frac{\eta_0}{2}\delta^3$ triples $(j, k, \ell) \in [\delta]^3$ satisfy $|t_j + u_k + v_\ell|_{\mathbb{T}} > \frac{r}{4}$.
- **Subcase 2b ($\mathcal{U}_{2b}$):** There exist subsets $S', T', U' \subseteq [\delta]$ with $k_1 := \delta - |S'|$, $k_2 := \delta - |T'|$, $k_3 := \delta - |U'|$ satisfying $0 \le k_1, k_2, k_3 \le \eta_0 \delta$ and $k := k_1 + k_2 + k_3 \ge 1$, together with subsets $S \subseteq S', T \subseteq T', U \subseteq U'$ of sizes $|S|, |T|, |U| \ge (1 - \eta_0)\delta$ and centers $\alpha, \beta, \gamma \in \mathbb{T}$ with $|\alpha + \beta + \gamma|_{\mathbb{T}} \le r$, such that:
  1. $|t_j - \alpha|_{\mathbb{T}} \le 4r$ for all $j \in S'$, $|t_j - \alpha|_{\mathbb{T}} \le r$ for all $j \in S$, and $|t_j - \alpha|_{\mathbb{T}} > 4r$ for all $j \in \overline{S'}$ (and analogously for $(u, \beta, T, T')$ and $(v, \gamma, U, U')$);
  2. Every triple $(j, k, \ell)$ in the three pairwise-disjoint outlier blocks $\overline{S'}\times T\times U$, $S\times\overline{T'}\times U$, and $S\times T\times\overline{U'}$ (each disjoint from $S'\times T'\times U'$) satisfies $|t_j + u_k + v_\ell|_{\mathbb{T}} > r$.

**Proof.** Suppose $(t, u, v) \notin \mathcal{U}_{2a}$, so strictly fewer than $\frac{\eta_0}{2}\delta^3$ triples $(j, k, \ell)$ satisfy $|t_j + u_k + v_\ell|_{\mathbb{T}} > \frac{r}{4}$. By averaging over $(k, \ell) \in [\delta]^2$, there exists $(k_0, \ell_0)$ such that at most $\frac{\eta_0}{2}\delta$ indices $j$ satisfy $|t_j + u_{k_0} + v_{\ell_0}|_{\mathbb{T}} > \frac{r}{4}$. Setting $\alpha := -(u_{k_0} + v_{\ell_0}) \pmod{2\pi}$, the set $S := \{j : |t_j - \alpha|_{\mathbb{T}} \le \frac{r}{4}\}$ has $|S| \ge (1 - \frac{\eta_0}{2})\delta \ge (1 - \eta_0)\delta$. Symmetrically, we obtain $\beta, \gamma \in \mathbb{T}$ and $T := \{k : |u_k - \beta|_{\mathbb{T}} \le \frac{r}{4}\}$, $U := \{\ell : |v_\ell - \gamma|_{\mathbb{T}} \le \frac{r}{4}\}$ with $|T|, |U| \ge (1 - \frac{\eta_0}{2})\delta$. Since $|S\times T\times U| \ge (1 - \frac{\eta_0}{2})^3\delta^3 > \frac{\eta_0}{2}\delta^3$ (for $\eta_0 \le \frac{1}{10}$), there exists $(j^*, k^*, \ell^*) \in S\times T\times U$ with $|t_{j^*} + u_{k^*} + v_{\ell^*}|_{\mathbb{T}} \le \frac{r}{4}$. By the triangle inequality on $\mathbb{T}$,
$$|\alpha + \beta + \gamma|_{\mathbb{T}} \le |t_{j^*} - \alpha|_{\mathbb{T}} + |u_{k^*} - \beta|_{\mathbb{T}} + |v_{\ell^*} - \gamma|_{\mathbb{T}} + |t_{j^*} + u_{k^*} + v_{\ell^*}|_{\mathbb{T}} \le r.$$
Now set $S' := \{j : |t_j - \alpha|_{\mathbb{T}} \le 4r\} \supseteq S$, $T' := \{k : |u_k - \beta|_{\mathbb{T}} \le 4r\} \supseteq T$, $U' := \{\ell : |v_\ell - \gamma|_{\mathbb{T}} \le 4r\} \supseteq U$, so $k_i \le \eta_0\delta$. If $k_1 = k_2 = k_3 = 0$, then every $t_j$ lies within $4r < \frac{\pi}{2}$ of $\alpha$ with at least $(1-\eta_0)\delta$ of them within $r$, so the unwrapped mean $\bar{t} = \frac{1}{\delta}\sum t_j$ satisfies $|\bar{t} - \alpha|_{\mathbb{T}} \le (1-\eta_0)r + 4\eta_0 r \le 2r$, hence $|\hat{t}_j| = |t_j - \bar{t}| \le 6r \le 8r$ (same for $\hat{u}, \hat{v}$) and $|\bar{t} + \bar{u} + \bar{v}|_{\mathbb{T}} \le r + 6r = 7r \le 8r$, contradicting $(t, u, v) \notin \mathcal{N}(r)$. Thus $k \ge 1$. Finally, for any $j \in \overline{S'}$, $k \in T$, $\ell \in U$, the reverse triangle inequality gives
$$|t_j + u_k + v_\ell|_{\mathbb{T}} \ge |t_j - \alpha|_{\mathbb{T}} - |u_k - \beta|_{\mathbb{T}} - |v_\ell - \gamma|_{\mathbb{T}} - |\alpha + \beta + \gamma|_{\mathbb{T}} > 4r - r - r - r = r,$$
and similarly on $S\times\overline{T'}\times U$ and $S\times T\times\overline{U'}$. $\square$

---

## 3. Proof of Theorem 1 and Corollary 1 (Real-Torus Positivity)

Fix $r := \frac{1}{320}$ (so $8r = \frac{1}{40}$) and $\eta_0 := \frac{1}{10}$. Assume $\delta \ge 40$ and $|m - \frac{\delta^2}{2}| \le c_1 \delta^{3/2}$ with $c_1 > 0$ to be fixed below; for $\delta \ge \delta_1$ large enough, $|p - \frac{1}{2}| \le \frac{1}{10}$, so $pq \in [\frac{6}{25}, \frac{1}{4}]$ (in particular $pq > \frac{1}{6}$!). Write the integrand of (2.1) as $G(t, u, v) := |\Delta(e^{it})\Delta(e^{iu})\Delta(e^{iv})|^2 \prod_{j,k,\ell=1}^\delta F_p(t_j + u_k + v_\ell)$.

### Step 3.1: Uniform Strong Convexity of $V = -\log|G|$ on $\mathcal{N}_0$

On $\mathcal{N} := \mathcal{N}(r)$, Lemma 2.3(1) gives unique centered coordinates $(\alpha, \beta, \gamma, \hat{t}, \hat{u}, \hat{v})$ with $\|\hat{t}\|_\infty, \|\hat{u}\|_\infty, \|\hat{v}\|_\infty, |\bar{s}| \le 8r = \frac{1}{40}$, where $\bar{s} := \alpha + \beta + \gamma \in [-8r, 8r]$. By $S_\delta^3$-symmetry of $G$ and integrating out the two free angles $(\alpha, \beta) \in \mathbb{T}^2$,
$$\frac{1}{(\delta!)^3} \int_{\mathcal{N}} G\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}} = \frac{\delta^{3/2}}{(2\pi)^{3\delta - 2}} \int_{\mathcal{N}_0} G(\hat{t}, \hat{u}, \hat{v}, \bar{s})\,d\hat{t}\,d\hat{u}\,d\hat{v}\,d\bar{s},$$
where $\mathcal{N}_0 := \{(\hat{t}, \hat{u}, \hat{v}, \bar{s}) : \hat{t}_1 < \dots < \hat{t}_\delta,\; \hat{u}_1 < \dots < \hat{u}_\delta,\; \hat{v}_1 < \dots < \hat{v}_\delta,\; \|\hat{t}\|_\infty, \|\hat{u}\|_\infty, \|\hat{v}\|_\infty, |\bar{s}| < 8r\}$.

Let $V := -\log|G| = V_{\mathrm{Vand}}(\hat{t}) + V_{\mathrm{Vand}}(\hat{u}) + V_{\mathrm{Vand}}(\hat{v}) + \sum_{j,k,\ell=1}^\delta g(\omega_{jk\ell})$, where $\omega_{jk\ell} := \hat{t}_j + \hat{u}_k + \hat{v}_\ell + \bar{s}$ ($|\omega_{jk\ell}| \le 32r = \frac{1}{10}$), $V_{\mathrm{Vand}}(\hat{t}) := -\sum_{a < b} \log(4\sin^2\frac{\hat{t}_b - \hat{t}_a}{2})$, and $g(\omega) := -\frac{1}{2}\log(1 - 4pq\sin^2(\omega/2))$.
- Each Vandermonde summand has second derivative $+\frac{1}{2}\csc^2(\frac{\hat{t}_b - \hat{t}_a}{2}) > 0$ along $e_b - e_a$, so $\nabla^2 V_{\mathrm{Vand}} \succeq 0$.
- For $|\omega| \le \frac{1}{10}$, direct differentiation gives $g'(\omega) = \frac{pq\sin\omega}{1 - 4pq\sin^2(\omega/2)}$ and
  $$g''(\omega) = \frac{pq\cos\omega(1 - 4pq\sin^2(\omega/2)) + 2(pq)^2\sin^2\omega}{(1 - 4pq\sin^2(\omega/2))^2} \ge pq\cos(1/10) \ge \frac{pq}{2}.$$
Summing $\frac{pq}{2}\sum_{j,k,\ell=1}^\delta (\dot{t}_j + \dot{u}_k + \dot{v}_\ell + \dot{s})^2 = \frac{pq}{2}(\delta^2(\|\dot{t}\|_2^2 + \|\dot{u}\|_2^2 + \|\dot{v}\|_2^2) + \delta^3\dot{s}^2)$ (since $\sum \dot{t}_j = \sum \dot{u}_k = \sum \dot{v}_\ell = 0$), we obtain on $\mathcal{N}_0$:
$$\nabla^2 V \succeq \frac{pq}{2}\,\mathrm{diag}\!\left(\delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^3\right). \tag{3.1}$$

### Step 3.2: Integration-by-Parts Moment Bounds under $\mu \propto |G|\mathbf{1}_{\mathcal{N}_0}$

Let $\mu$ be the probability measure proportional to $|G| = e^{-V}$ on $\mathcal{N}_0$, and write $T_{2q} := \sum_{j=1}^\delta \hat{t}_j^{2q}$, $U_{2q} := \sum_k \hat{u}_k^{2q}$, $V_{2q} := \sum_\ell \hat{v}_\ell^{2q}$.
For any $q \in \{1, 2\}$, define the vector field $W^{(q)} := (W^{(q)}(\hat{t}), W^{(q)}(\hat{u}), W^{(q)}(\hat{v}), \bar{s}^{2q-1})$ on $H_{0,\delta}^3 \times \mathbb{R}$, where $W^{(q)}_j(\hat{t}) := \hat{t}_j^{2q-1} - \frac{1}{\delta}\sum_{a=1}^\delta \hat{t}_a^{2q-1}$. Integrating $\mathrm{div}(W^{(q)} e^{-V})$ over $\mathcal{N}_{0,\varepsilon} := \{x \in \mathcal{N}_0 : \hat{t}_{a+1}-\hat{t}_a, \hat{u}_{a+1}-\hat{u}_a, \hat{v}_{a+1}-\hat{v}_a > \varepsilon\}$ and letting $\varepsilon \downarrow 0$:
- On every diagonal face $\hat{t}_{a+1} - \hat{t}_a = \varepsilon$, $e^{-V} = O(\varepsilon^2) \to 0$ uniformly while $W^{(q)}$ is bounded.
- On the outer face $\hat{t}_\delta = +8r$, $\hat{t}_\delta = \max_a \hat{t}_a \implies W^{(q)}_\delta \ge 0$; on $\hat{t}_1 = -8r$ (outward normal $-e_1$), $-W^{(q)}_1 \ge 0$; on $\bar{s} = \pm 8r$, $\bar{s}^{2q-1}\cdot (\pm 1) > 0$.
Thus the boundary integral is $\ge 0$, yielding $\mathbb{E}_\mu[\langle W^{(q)}, \nabla V\rangle] \le \mathbb{E}_\mu[\mathrm{div}(W^{(q)})] \le (2q-1)\mathbb{E}_\mu[T_{2q-2} + U_{2q-2} + V_{2q-2} + \bar{s}^{2q-2}]$.

Now lower-bound $\langle W^{(q)}, \nabla V\rangle$:
1. **Vandermonde part:** Since $0 < x\cot(x/2) \le 2$ on $(0, \pi)$ and $\hat{t}_b^{2q-1} - \hat{t}_a^{2q-1} = (\hat{t}_b - \hat{t}_a)\sum_{m=0}^{2q-2}\hat{t}_a^m \hat{t}_b^{2q-2-m}$ with $\hat{t}_a^m \hat{t}_b^{2q-2-m} \le \frac{1}{2}(\hat{t}_a^{2q-2} + \hat{t}_b^{2q-2})$ by Young's inequality (as $2q-2$ is even),
   $$\langle W^{(q)}(\hat{t}), \nabla V_{\mathrm{Vand}}(\hat{t})\rangle = -\sum_{1\le a < b \le \delta} (\hat{t}_b^{2q-1} - \hat{t}_a^{2q-1})\cot\!\left(\frac{\hat{t}_b - \hat{t}_a}{2}\right) \ge -(2q-1)(\delta - 1) T_{2q-2}. \tag{3.2}$$
2. **Bernoulli part:** On $|\omega| \le \frac{1}{10}$, write $g'(\omega) = pq\omega + r_g(\omega)$. From $g'(\omega) = \frac{pq\sin\omega}{1 - 4pq\sin^2(\omega/2)}$ and $\sin\omega = \omega + O(\omega^3)$, direct computation gives $|r_g(\omega)| \le 2pq|\omega|^3$ on $|\omega| \le \frac{1}{10}$.
   - For $q = 1$: since $\omega g'(\omega) \ge \frac{pq}{2}\omega^2$ directly from $g'' \ge \frac{pq}{2}$ and $g'(0)=0$, summing over $(j,k,\ell)$ gives $\langle W^{(1)}, \nabla V_{\mathrm{Bern}}\rangle \ge \frac{pq}{2}(\delta^2(T_2+U_2+V_2) + \delta^3\bar{s}^2)$. Combining with (3.2) ($T_0 = \delta$, $\mathrm{div}\,W^{(1)} = 3\delta - 2$) gives
     $$\mathbb{E}_\mu\!\left[T_2 + U_2 + V_2 + \delta\bar{s}^2\right] \le \frac{6}{pq}. \tag{3.3}$$
   - For $q = 2$: the linear part gives $\sum_{j,k,\ell} pq\omega_{jk\ell}(W^{(2)}_j(\hat{t}) + W^{(2)}_k(\hat{u}) + W^{(2)}_\ell(\hat{v}) + \bar{s}^3) = pq\delta^2(T_4 + U_4 + V_4 + \delta\bar{s}^4)$ (as $\sum W^{(2)}_j = 0$ and $\sum \hat{t}_j = 0$). For the remainder $r_g(\omega)$, using $|\omega_{jk\ell}|^3 \le 16(|\hat{t}_j|^3 + |\hat{u}_k|^3 + |\hat{v}_\ell|^3 + |\bar{s}|^3)$, $|\hat{t}_j|, |\hat{u}_k|, |\hat{v}_\ell|, |\bar{s}| \le \frac{1}{40}$, and Hölder's inequality $\sum_j |\hat{t}_j|^3 \cdot \sum_k |\hat{u}_k|^3 \le \frac{1}{40^2}\delta(\sum_j \hat{t}_j^4 + \sum_k \hat{u}_k^4)$:
     $$\left|\sum_{j,k,\ell} W^{(2)}_j(\hat{t}) r_g(\omega_{jk\ell})\right| \le 2pq \cdot \frac{16 \cdot 8}{40^2}\,\delta^2(T_4 + U_4 + V_4 + \delta\bar{s}^4) \le \frac{pq}{10}\delta^2(T_4 + U_4 + V_4 + \delta\bar{s}^4).$$
     Summing the four directions leaves $\ge \frac{pq}{2}\delta^2(T_4 + U_4 + V_4 + \delta\bar{s}^4)$, and combining with (3.2) and (3.3) yields
     $$\mathbb{E}_\mu\!\left[T_4 + U_4 + V_4 + \delta\bar{s}^4\right] \le \frac{40}{(pq)^2\delta}. \tag{3.4}$$
3. **Fourth moments of $T_2$ and $\bar{s}$ via Brascamp–Lieb (Lemma 2.4 with $\kappa_0 = \frac{pq}{2}$):**
   - Applying (2.15) to $f = T_2$ ($\|\nabla_{\hat{t}} T_2\|_2^2 = 4 T_2$) gives $\mathrm{Var}_\mu(T_2) \le \frac{8}{pq\delta^2}\mathbb{E}_\mu[T_2] \le \frac{48}{(pq)^2\delta^2}$, so $\mathbb{E}_\mu[T_2^2] = (\mathbb{E}_\mu[T_2])^2 + \mathrm{Var}_\mu(T_2) \le \frac{40}{(pq)^2}$ (same for $U_2, V_2$).
   - Since $\mu$ is invariant under $(\hat{t}_1,\dots,\hat{t}_\delta; \hat{u}; \hat{v}; \bar{s}) \mapsto (-\hat{t}_\delta,\dots,-\hat{t}_1; -\hat{u}_{\mathrm{rev}}; -\hat{v}_{\mathrm{rev}}; -\bar{s})$, we have $\mathbb{E}_\mu[\bar{s}] = 0$. Applying (2.15) to $f = \bar{s}$ gives $\mathbb{E}_\mu[\bar{s}^2] = \mathrm{Var}_\mu(\bar{s}) \le \frac{2}{pq\delta^3}$, and applying (2.15) to $f = \bar{s}^2$ gives $\mathrm{Var}_\mu(\bar{s}^2) \le \frac{8}{pq\delta^3}\mathbb{E}_\mu[\bar{s}^2] \le \frac{16}{(pq)^2\delta^6}$, hence
     $$\mathbb{E}_\mu[\bar{s}^4] \le \frac{20}{(pq)^2\delta^6}. \tag{3.5}$$

### Step 3.3: Phase Variance Bound and Positivity on $\mathcal{N}$

Let $\Phi := \sum_{j,k,\ell=1}^\delta \phi_p(\omega_{jk\ell})$ be the exact total phase of $G$ on $\mathcal{N}_0$. Under the order-reversing sign flip $(\hat{t}, \hat{u}, \hat{v}, \bar{s}) \mapsto (-\hat{t}_{\mathrm{rev}}, -\hat{u}_{\mathrm{rev}}, -\hat{v}_{\mathrm{rev}}, -\bar{s})$ (which preserves $\mathcal{N}_0$ and $|G|$), $\Phi$ changes sign, so $\mathbb{E}_\mu[\Phi] = 0$.
By Lemma 2.2(2), on $|\omega| \le \frac{1}{10}$ we have $|\phi'_p(\omega)| \le |2p-1|\omega^2$. Hence
$$\left|\frac{\partial\Phi}{\partial\hat{t}_j}\right| \le |2p-1|\sum_{k,\ell=1}^\delta (\hat{t}_j + \hat{u}_k + \hat{v}_\ell + \bar{s})^2 = |2p-1|\left(\delta^2\hat{t}_j^2 + \delta(U_2 + V_2) + \delta^2\bar{s}^2 + 2\delta^2\hat{t}_j\bar{s}\right),$$
so by Cauchy–Schwarz, $\sum_{j=1}^\delta (\partial_{\hat{t}_j}\Phi)^2 \le 4(2p-1)^2\left(2\delta^4 T_4 + \delta^3(U_2^2 + V_2^2) + 2\delta^5\bar{s}^4\right)$. Likewise $|\partial_{\bar{s}}\Phi| \le |2p-1|(\delta^2(T_2 + U_2 + V_2) + \delta^3\bar{s}^2)$. Plugging into Lemma 2.4 (with $\kappa_0 = \frac{pq}{2}$) and substituting (3.4)–(3.5) and $\mathbb{E}_\mu[T_2^2] \le \frac{40}{(pq)^2}$ yields an explicit constant $K_1 \le 4000$ such that
$$\mathbb{E}_\mu[\Phi^2] = \mathrm{Var}_\mu(\Phi) \le K_1\,\frac{(2p-1)^2\delta}{(pq)^3} = 4K_1\,\frac{(m - \delta^2/2)^2}{(pq)^3\delta^3}. \tag{3.6}$$
Choose $c_1 := (400 K_1)^{-1/2} \cdot (6/25)^{3/2} > 0$. Whenever $|m - \delta^2/2| \le c_1\delta^{3/2}$ and $pq \ge \frac{6}{25}$, (3.6) gives $\mathbb{E}_\mu[\Phi^2] \le \frac{1}{2}$. By $\cos\Phi \ge 1 - \frac{1}{2}\Phi^2$,
$$\mathrm{Re}\!\left(\frac{1}{(\delta!)^3}\int_{\mathcal{N}} G\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}\right) = \mathbb{E}_\mu[\cos\Phi] \cdot \frac{1}{(\delta!)^3}\int_{\mathcal{N}} |G|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}} \ge \frac{3}{4}\, I_{\mathrm{in}}, \qquad I_{\mathrm{in}} := \frac{1}{(\delta!)^3}\int_{\mathcal{N}} |G|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}. \tag{3.7}$$

### Step 3.4: Lower Bound on $I_{\mathrm{in}}$ and Tail Domination on $\mathbb{T}^{3\delta}\setminus\mathcal{N}$

**Lower bound on $I_{\mathrm{in}}$:** On $\mathcal{N}$, $4\sin^2(\frac{\hat{t}_b-\hat{t}_a}{2}) \ge (\hat{t}_b-\hat{t}_a)^2 e^{-(\hat{t}_b-\hat{t}_a)^2/10}$, so $|\Delta(e^{i\hat{t}})|^2 \ge |\Delta(\hat{t})|^2 e^{-\frac{\delta}{10} T_2}$ (using $\sum_{a<b}(\hat{t}_b-\hat{t}_a)^2 = \delta T_2$). By Lemma 2.2(3), on $|\omega| \le \frac{1}{10}$, $\log|F_p(\omega)| \ge -\frac{pq}{2}\omega^2 - 16pq\omega^4$, so summing over $(j,k,\ell)$ gives $\log\prod |F_p(\omega_{jk\ell})| \ge -\frac{pq}{2}(\delta^2(T_2+U_2+V_2) + \delta^3\bar{s}^2) - 256 pq(\delta^2(T_4+U_4+V_4) + \delta^3\bar{s}^4)$. Let $\mathcal{B} \subset \mathcal{N}$ be the event where $|\bar{s}| \le 10(pq\delta^3)^{-1/2}$ and $T_2, U_2, V_2 \le \frac{10}{pq}$, $T_4, U_4, V_4 \le \frac{1000}{(pq)^2\delta}$. For $\delta \ge \delta_1$ sufficiently large, every point of $\mathcal{B}$ satisfies $\|\hat{t}\|_\infty \le T_4^{1/4} \le \frac{6}{\sqrt{pq}\delta^{1/4}} < 8r$ (so $\mathcal{B} \subset \mathcal{N}$). Under the product of the 3 traceless GUE measures (parameter $a = pq\delta^2$) and $\bar{s} \sim \mathcal{N}(0, (pq\delta^3)^{-1})$, Lemma 2.3(4) and Markov's inequality give $\mathbb{P}(\mathcal{B}^c) \le \frac{1}{100} + 3(\frac{1}{10} + \frac{3}{1000}) < \frac{1}{2}$. Pointwise on $\mathcal{B}$, the error exponent is at least $-C_{\mathrm{base}}\frac{\delta}{pq}$ (with $C_{\mathrm{base}} := 10^6$). Hence
$$I_{\mathrm{in}} \ge \frac{1}{2}\exp\!\left(-C_{\mathrm{base}}\frac{\delta}{pq}\right) M(\delta, pq). \tag{3.8}$$

**Upper bound on $J_{\mathrm{out}} := \frac{1}{(\delta!)^3}\int_{\mathbb{T}^{3\delta}\setminus\mathcal{N}} |G|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}$:** By Lemma 2.5, $\mathbb{T}^{3\delta}\setminus\mathcal{N} \subseteq \mathcal{U}_{2a} \cup \mathcal{U}_{2b}$.
- **On $\mathcal{U}_{2a}$:** At least $\frac{\eta_0}{2}\delta^3$ triples have $|\omega_{jk\ell}|_{\mathbb{T}} > \frac{r}{4}$, where $|F_p(\omega)| \le e^{-2pq\sin^2(r/8)} \le e^{-c_a pq}$ ($c_a := \frac{r^2}{40}$). Since $\frac{1}{(\delta!)^3}\int_{\mathbb{T}^{3\delta}} |\Delta(e^{it})\Delta(e^{iu})\Delta(e^{iv})|^2 \frac{dt\,du\,dv}{(2\pi)^{3\delta}} = 1$ (Schur orthogonality for $\lambda = \varnothing$),
  $$J_{2a} := \frac{1}{(\delta!)^3}\int_{\mathcal{U}_{2a}} |G|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}} \le \exp\!\left(-\frac{\eta_0 c_a}{2}\,pq\delta^3\right).$$
  By (2.11) and (3.8), $I_{\mathrm{in}} \ge \exp(-\frac{3}{2}\delta^2\log(pq\delta) - 10\delta^2 - C_{\mathrm{base}}\frac{\delta}{pq})$, so $J_{2a} \le \frac{1}{8} I_{\mathrm{in}}$ for all $\delta \ge \delta_1$.
- **On $\mathcal{U}_{2b}$:** Union-bound over the $\binom{\delta}{k_1}\binom{\delta}{k_2}\binom{\delta}{k_3} \le \delta^k$ choices of $(S', T', U')$ with $1 \le k = k_1 + k_2 + k_3$, $k_i \le \eta_0\delta$, $r_i = \delta - k_i$. On the region $\mathcal{R}(S', T', U')$:
  1. **Outlier triples:** On the three disjoint blocks $\overline{S'}\times T\times U$, $S\times\overline{T'}\times U$, $S\times T\times\overline{U'}$ (total size $\ge k(1-\eta_0)^2\delta^2 \ge \frac{4}{5}k\delta^2$), every triple satisfies $|\omega_{jk\ell}|_{\mathbb{T}} > r$, contributing $\le \exp(-c_b pq k\delta^2)$ with $c_b := \frac{4}{5}\cdot 2\sin^2(r/2) > \frac{r^2}{3}$.
  2. **Cluster triples ($S'\times T'\times U'$):** For every $|\omega| \le \frac{1}{2}$ and $pq \ge \frac{6}{25}$, we have $\sin^2(\omega/2) \ge \frac{\omega^2}{4} - \frac{\omega^4}{48}$, hence $x := 4pq\sin^2(\omega/2) \ge pq\omega^2 - \frac{pq}{12}\omega^4$. Using $-\frac{1}{2}\log(1-x) \ge \frac{x}{2} + \frac{x^2}{4}$ (from the Taylor series for $x \in [0, 1)$), we get
     $$-\frac{1}{2}\log(1 - 4pq\sin^2(\omega/2)) \ge \frac{pq}{2}\omega^2 + \frac{pq}{4}\!\left(pq - \frac{1}{6}\right)\omega^4 - \frac{p^2q^2}{24}\omega^6 \ge \frac{pq}{2}\omega^2,$$
     since $pq - \frac{1}{6} \ge \frac{11}{150} > \frac{1}{24}\cdot\frac{1}{4}\cdot\frac{1}{4} \ge \frac{pq}{6}\omega^2$ on $|\omega| \le \frac{1}{2}$. Because $|\omega_{jk\ell}| \le 16r = \frac{1}{20} < \frac{1}{2}$ on $S'\times T'\times U'$,
     $$\prod_{(j,k,\ell)\in S'\times T'\times U'} |F_p(\omega_{jk\ell})| \le \exp\!\left(-\frac{pq}{2}\left(r_2 r_3 T'_2 + r_1 r_3 U'_2 + r_1 r_2 V'_2 + r_1 r_2 r_3 (\bar{s}')^2\right)\right).$$
  3. **Vandermonde & outlier integration:** Split $|\Delta(e^{it})|^2 \le |\Delta(\hat{t}_{S'})|^2 \cdot 4^{\binom{k_1}{2} + k_1 r_1} \le |\Delta(\hat{t}_{S'})|^2 \cdot 4^{k_1\delta}$. Integrating out the $k$ outlier angles over $\mathbb{T}^k$ (producing $(2\pi)^k$), then $(\bar{t}_{S'}, \bar{u}_{T'}, \bar{v}_{U'})$ and $(\hat{t}_{S'}, \hat{u}_{T'}, \hat{v}_{U'})$ over $H_{0,r_1}\times H_{0,r_2}\times H_{0,r_3}$, and applying Lemma 2.3(3) (where $(2\pi)^k \cdot (2\pi)^{-k/2} = (2\pi)^{k/2}$) gives
     $$J_{2b} \le M(\delta, pq) \sum_{\substack{0 \le k_1,k_2,k_3 \le \eta_0\delta \\ k = k_1+k_2+k_3 \ge 1}} \delta^k (2\pi)^{k/2} \cdot 4^{k\delta} \cdot (6\,pq\delta)^{k\delta} e^{2k\delta} \cdot e^{-c_b pq k\delta^2}.$$
  Comparing with (3.8), for every $k \ge 1$ the exponent of $\frac{J_{2b}}{I_{\mathrm{in}}}$ is at most $C_{\mathrm{base}}\frac{\delta}{pq} + k\delta\log(24 e^2 pq\delta) + k\log(3\delta) - c_b pq k\delta^2 \le -\frac{c_b}{2}pq k\delta^2$ for all $\delta \ge \delta_1$, giving $J_{2b} \le \frac{1}{8} I_{\mathrm{in}}$.

Combining with (3.7) gives $k_m(\delta) = e^{\delta^3 H(p)}\mathrm{Re}(\int_{\mathbb{T}^{3\delta}} G) \ge e^{\delta^3 H(p)}(\frac{3}{4} - \frac{1}{8} - \frac{1}{8}) I_{\mathrm{in}} = \frac{1}{2}e^{\delta^3 H(p)} I_{\mathrm{in}} > 0$, proving **Theorem 1**.

**Proof of Corollary 1.** Set $\delta := \lceil\sqrt{2m}\rceil$. Then $(\delta - 1)^2 < 2m \le \delta^2$, so $0 \le \frac{\delta^2}{2} - m < \delta$. For $m \ge m_1 := \max(\delta_1^2, \lceil c_1^{-4}\rceil)$, we have $\delta \ge \max(\delta_1, c_1^{-2})$, whence $|m - \frac{\delta^2}{2}| < \delta \le c_1\delta^{3/2}$. Theorem 1 gives $k_m(\delta) > 0$, so $e'(m) \le \delta = \lceil\sqrt{2m}\rceil$. $\square$

---

## 4. Proof of Theorem 2 and Corollary 2 (Complex Steepest-Descent Contour)

### 4.1 Explicit $C^2$ Contour Deformation and Stokes' Theorem

Fix a small constant $\rho_0 \in (0, 10^{-4}]$ (specified explicitly in Lemmas 4.3–4.5), set $r := \frac{\rho_0}{32}$ (so $8r = \frac{\rho_0}{4}$) and $\eta_0 := 10^{-6}$, and let $c := \frac{1 - 2p}{6} \in (-\frac{1}{6}, \frac{1}{6})$.

Define the explicit even $2\pi$-periodic function $h : \mathbb{T} \to [0, \frac{13}{6}\rho_0^2]$ on $|\tau| \le \pi$ by:
$$h(\tau) := \begin{cases} \tau^2, & |\tau| \le \rho_0, \\ \rho_0^2\,P\!\left(\frac{|\tau| - \rho_0}{\rho_0}\right), & \rho_0 \le |\tau| \le 2\rho_0, \\ \frac{13}{6}\rho_0^2, & 2\rho_0 \le |\tau| \le \pi, \end{cases} \qquad P(s) := 1 + 2s + s^2 - \frac{10}{3}s^3 + \frac{3}{2}s^4. \tag{4.1}$$
Direct evaluation gives $P(0) = 1$, $P'(0) = 2$, $P''(0) = 2$, $P(1) = \frac{13}{6}$, $P'(1) = P''(1) = 0$, $P'(s) = 2(1+3s)(1-s)^2 \ge 0$ on $[0, 1]$, and $\max_{s\in[0,1]} P'(s) = P'(\frac{1}{9}) = \frac{512}{243} < 3$. Hence $h \in C^2(\mathbb{T})$ with $0 \le h(\tau) \le \frac{13}{6}\rho_0^2$ and $|h'(\tau)| \le 3\rho_0$ everywhere on $\mathbb{T}$.

For $t = (t_1, \dots, t_\delta) \in \mathbb{T}^\delta$, define the $S_\delta$-equivariant, shift-invariant $C^2$ imaginary shift
$$\eta_j(t) := -c\!\left(\frac{1}{\delta}\sum_{b=1}^\delta h(t_j - t_b) + \frac{1}{2\delta^2}\sum_{a,b=1}^\delta h(t_a - t_b)\right), \qquad \theta_j(t) := t_j + i\eta_j(t), \tag{4.2}$$
and define $\phi_k(u) := u_k + i\eta_k(u)$ and $\psi_\ell(v) := v_\ell + i\eta_\ell(v)$ identically.

**Lemma 4.1 (Stokes Homotopy and Jacobian Properties).**
1. *(Exact integral equality)* For every $\delta \ge 2$ and $1 \le m \le \delta^2 - 1$,
   $$k_m(\delta) = \frac{e^{\delta^3 H(p)}}{(\delta!)^3} \int_{[-\pi,\pi]^{3\delta}} G_\Gamma(t, u, v)\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}, \tag{4.3}$$
   where
   $$G_\Gamma(t,u,v) := \Delta(e^{i\theta})\Delta(e^{-i\theta})\Delta(e^{i\phi})\Delta(e^{-i\phi})\Delta(e^{i\psi})\Delta(e^{-i\psi}) \prod_{j,k,\ell=1}^\delta F_p(\theta_j + \phi_k + \psi_\ell) \cdot \det(I_\delta + i M(t))\det(I_\delta + i M(u))\det(I_\delta + i M(v)),$$
   with Jacobian matrix $M(t)_{jk} := \frac{\partial \eta_j}{\partial t_k}$.
2. *(Global bounds on $\mathbb{T}^\delta$)* Everywhere on $\mathbb{T}^\delta$: $|\eta_j(t)| \le \frac{13}{24}\rho_0^2 < \rho_0^2$; $|\eta_b(t) - \eta_a(t)| \le \frac{1}{2}\rho_0 |t_b - t_a|_{\mathbb{T}}$; $\|M(t)\|_\infty \le 2\rho_0$, $\|M(t)\|_1 \le 2\rho_0$, hence $\|M(t)\|_{\mathrm{op}} \le 2\rho_0 < \frac{1}{4}$; and $|\det(I_\delta + iM(t))| \le e^{2\rho_0\delta} \le e^{3\rho_0\delta}$.
3. *(Exact structure on $\mathcal{N}(r)$)* Whenever all $|t_a - t_b|_{\mathbb{T}} \le \rho_0$ (in particular on $\mathcal{N}(r)$, where $|\hat{t}_j| \le 8r = \frac{\rho_0}{4}$),
   $$\eta_j(t) = -c\!\left(\hat{t}_j^2 + \frac{2}{\delta}T_2\right), \qquad M(t)_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k). \tag{4.4}$$
   Thus $M(t)$ is linear in $\hat{t}$ with $\mathrm{tr}(M(t)) = 0$ and Frobenius norm $\|M(t)\|_F^2 \le 2 T_2$, and satisfies $M(-\hat{t}) = -M(\hat{t})$. Moreover, on $\mathcal{N}(r)$, $G_\Gamma(-\hat{t}, -\hat{u}, -\hat{v}, -\bar{s}) = \overline{G_\Gamma(\hat{t}, \hat{u}, \hat{v}, \bar{s})}$.

**Proof.**
1. Consider the holomorphic $(3\delta, 0)$-form on $(\mathbb{C}^*)^{3\delta}$:
   $$\Omega := \Delta(x)\Delta(x^{-1})\Delta(y)\Delta(y^{-1})\Delta(z)\Delta(z^{-1})(x_1\cdots z_\delta)^{-m}\prod_{j,k,\ell=1}^\delta \frac{1+u x_j y_k z_\ell}{1+u} \bigwedge_{j=1}^\delta\frac{dx_j}{2\pi i x_j}\wedge\bigwedge_{k=1}^\delta\frac{dy_k}{2\pi i y_k}\wedge\bigwedge_{\ell=1}^\delta\frac{dz_\ell}{2\pi i z_\ell}.$$
   Since $\Omega$ is a holomorphic top-degree form on $(\mathbb{C}^*)^{3\delta}$, $d\Omega = \partial\Omega + \bar{\partial}\Omega = 0$. The $C^2$ homotopy $H : [0, 1] \times \mathbb{T}^{3\delta} \to (\mathbb{C}^*)^{3\delta}$ given by $x_j = e^{-\lambda\eta_j(t) + it_j}$, $y_k = e^{-\lambda\eta_k(u) + iu_k}$, $z_\ell = e^{-\lambda\eta_\ell(v) + iv_\ell}$ never hits any coordinate hyperplane (as $e^{-\lambda\eta} > 0$). By Stokes' theorem, $\int_{\Gamma}\Omega - \int_{\mathbb{T}^{3\delta}}\Omega = \int_{[0,1]\times\mathbb{T}^{3\delta}} H^*(d\Omega) = 0$. Pulling back $\frac{dx_j}{i x_j} = d\theta_j = \sum_k (\delta_{jk} + i M_{jk}) dt_k$ at $\lambda = 1$ yields (4.3).
2. From $|c| \le \frac{1}{6}$, $0 \le h \le \frac{13}{6}\rho_0^2$, and $|h'| \le 3\rho_0$: $|\eta_j| \le \frac{1}{6}(\frac{13}{6} + \frac{13}{12})\rho_0^2 = \frac{13}{24}\rho_0^2$; $|\eta_b - \eta_a| \le \frac{|c|}{\delta}\sum_x |h(t_b - t_x) - h(t_a - t_x)| \le \frac{1}{2}\rho_0 |t_b - t_a|_{\mathbb{T}}$. Differentiating (4.2) with respect to $t_k$ (using $h'(-\tau) = -h'(\tau)$ and $\frac{\partial}{\partial t_k}\sum_{a,b} h(t_a - t_b) = 2\sum_b h'(t_k - t_b)$) gives
   $$M_{jk} = -\delta_{jk}\frac{c}{\delta}\sum_{b=1}^\delta h'(t_j - t_b) + \frac{c}{\delta}h'(t_j - t_k) - \frac{c}{\delta^2}\sum_{b=1}^\delta h'(t_k - t_b).$$
   Thus $|M_{jj}| \le |c|(3\rho_0 + \frac{3\rho_0}{\delta}) \le \rho_0$ and $|M_{jk}| \le \frac{6|c|\rho_0}{\delta} \le \frac{\rho_0}{\delta}$ ($j\neq k$), whence $\|M\|_\infty \le \rho_0 + \frac{\delta-1}{\delta}\rho_0 < 2\rho_0$ and $\|M\|_1 \le \rho_0 + \frac{\delta-1}{\delta}\rho_0 < 2\rho_0$. By Schur's test, $\|M\|_{\mathrm{op}} \le \sqrt{\|M\|_1\|M\|_\infty} < 2\rho_0$. Every eigenvalue $\lambda$ of $M$ satisfies $|\lambda| \le \|M\|_{\mathrm{op}} < 2\rho_0$, so $|\det(I + iM)| = \prod_j |1 + i\lambda_j| \le (1 + 2\rho_0)^\delta \le e^{2\rho_0\delta}$.
3. When all $|t_a - t_b|_{\mathbb{T}} \le \rho_0$, $h(t_a - t_b) = (\hat{t}_a - \hat{t}_b)^2$ and $h'(t_a - t_b) = 2(\hat{t}_a - \hat{t}_b)$, so $\frac{1}{\delta}\sum_b (\hat{t}_j - \hat{t}_b)^2 = \hat{t}_j^2 + \frac{1}{\delta}T_2$ and $\frac{1}{2\delta^2}\sum_{a,b}(\hat{t}_a - \hat{t}_b)^2 = \frac{1}{\delta}T_2$, yielding $\eta_j(t) = -c(\hat{t}_j^2 + \frac{2}{\delta}T_2)$ and $M_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - \hat{t}_k) - \frac{2c}{\delta}\hat{t}_k = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$. Hence $\mathrm{tr}(M) = -2c(1+\frac{1}{\delta})\sum_j \hat{t}_j = 0$. Splitting $M = D + R$ with $D := \mathrm{diag}(-2c\hat{t}_j)$ and $R_{jk} := \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$ gives $\|D\|_F^2 = 4c^2 T_2$ and $\|R\|_F^2 = \frac{4c^2}{\delta^2}\sum_{j,k}(\hat{t}_j - 2\hat{t}_k)^2 = \frac{20c^2}{\delta}T_2$, so $\|M\|_F^2 \le 2(\|D\|_F^2 + \|R\|_F^2) \le 48c^2 T_2 \le 2 T_2$. Finally, negating $(\hat{t}, \hat{u}, \hat{v}, \bar{s})$ leaves $\eta$ invariant (even), sends $\theta \mapsto -\bar{\theta}$, $M \mapsto -M$, $\det(I+iM) \mapsto \det(I-iM) = \overline{\det(I+iM)}$, $F_p(\omega) \mapsto F_p(-\bar{\omega}) = \overline{F_p(\omega)}$, and $\Delta(e^{i\theta})\Delta(e^{-i\theta}) \mapsto \overline{\Delta(e^{i\theta})\Delta(e^{-i\theta})}$, giving $G_\Gamma(-\hat{t}, -\hat{u}, -\hat{v}, -\bar{s}) = \overline{G_\Gamma(\hat{t}, \hat{u}, \hat{v}, \bar{s})}$. $\square$

---

### 4.2 Exact Cubic Cancellation and Quartic Negativity Identity

**Lemma 4.2 (Exact Cancellation and Quartic Negativity for Equal or Unequal Clusters).**
Let $r_1, r_2, r_3 \ge 1$, let $\hat{t} \in H_{0,r_1}$, $\hat{u} \in H_{0,r_2}$, $\hat{v} \in H_{0,r_3}$, $\bar{s} \in \mathbb{R}$, and set $T_a := \sum_{j=1}^{r_1} \hat{t}_j^a$, $U_a := \sum_{k=1}^{r_2} \hat{u}_k^a$, $V_a := \sum_{\ell=1}^{r_3} \hat{v}_\ell^a$. Define
$$\tau_{jk\ell} := \hat{t}_j + \hat{u}_k + \hat{v}_\ell + \bar{s}, \qquad \eta^{\mathrm{cl}}_{jk\ell} := -c\!\left(\hat{t}_j^2 + \frac{2}{r_1}T_2 + \hat{u}_k^2 + \frac{2}{r_2}U_2 + \hat{v}_\ell^2 + \frac{2}{r_3}V_2\right), \qquad c := \frac{1-2p}{6}.$$
Then for every $p \in (0, 1)$:
1. *(Exact cubic imaginary cancellation)*
   $$\sum_{j=1}^{r_1}\sum_{k=1}^{r_2}\sum_{\ell=1}^{r_3} \left(-pq\,\tau_{jk\ell}\eta^{\mathrm{cl}}_{jk\ell} - \frac{pq(1-2p)}{6}\tau_{jk\ell}^3\right) = -\frac{pq(1-2p)}{6}\,r_1 r_2 r_3\,\bar{s}^3. \tag{4.5}$$
2. *(Exact quartic real identity and negativity)* Let
   $$Q_4 := \sum_{j=1}^{r_1}\sum_{k=1}^{r_2}\sum_{\ell=1}^{r_3} \left(\frac{pq}{2}(\eta^{\mathrm{cl}}_{jk\ell})^2 + \frac{pq(1-2p)}{2}\eta^{\mathrm{cl}}_{jk\ell}\tau_{jk\ell}^2 + \frac{pq(1-6pq)}{24}\tau_{jk\ell}^4\right).$$
   Writing $A' := r_2 r_3 T_4 + r_1 r_3 U_4 + r_1 r_2 V_4$, $B' := \frac{r_2 r_3}{r_1}T_2^2 + \frac{r_1 r_3}{r_2}U_2^2 + \frac{r_1 r_2}{r_3}V_2^2$, $C' := r_3 T_2 U_2 + r_1 U_2 V_2 + r_2 V_2 T_2$, $D' := \bar{s}(r_2 r_3 T_3 + r_1 r_3 U_3 + r_1 r_2 V_3)$, $E' := \bar{s}^2(r_2 r_3 T_2 + r_1 r_3 U_2 + r_1 r_2 V_2)$, and $F' := r_1 r_2 r_3 \bar{s}^4$, we have identically
   $$Q_4 = pq\!\left(-\frac{1-pq}{36}A' - \frac{1-4pq}{18}B' - \frac{pq}{2}C' - \frac{pq}{3}D' - \frac{pq}{2}E' + \frac{1-6pq}{24}F'\right), \tag{4.6}$$
   and consequently, for all $p \in (0, 1)$,
   $$Q_4 \le -\frac{pq}{144}\,A' + \frac{pq}{24}\,F'. \tag{4.7}$$

**Proof.** Let $X_j := \hat{t}_j^2 + \frac{2}{r_1}T_2$, $Y_k := \hat{u}_k^2 + \frac{2}{r_2}U_2$, $Z_\ell := \hat{v}_\ell^2 + \frac{2}{r_3}V_2$, so $\eta^{\mathrm{cl}}_{jk\ell} = -c(X_j + Y_k + Z_\ell)$ and $\sum_{j=1}^{r_1} X_j = 3 T_2$. Using $T_1 = U_1 = V_1 = 0$:
1. $\sum_{j,k,\ell} \tau_{jk\ell}(X_j + Y_k + Z_\ell) = (r_2 r_3 T_3 + r_1 r_3 U_3 + r_1 r_2 V_3) + 3\bar{s}(r_2 r_3 T_2 + r_1 r_3 U_2 + r_1 r_2 V_2)$, while $\sum_{j,k,\ell}\tau_{jk\ell}^3 = (r_2 r_3 T_3 + r_1 r_3 U_3 + r_1 r_2 V_3) + 3\bar{s}(r_2 r_3 T_2 + r_1 r_3 U_2 + r_1 r_2 V_2) + r_1 r_2 r_3\bar{s}^3$. Since $pq c = \frac{pq(1-2p)}{6}$, subtracting gives (4.5).
2. Direct expansion using $T_1 = U_1 = V_1 = 0$ yields:
   - $\sum (X_j + Y_k + Z_\ell)^2 = A' + 8 B' + 18 C'$ (since $\sum X_j^2 = T_4 + \frac{8}{r_1}T_2^2$ and $2\sum X_j Y_k = 18 T_2 U_2$);
   - $\sum (X_j + Y_k + Z_\ell)\tau_{jk\ell}^2 = A' + 2 B' + 6 C' + 2 D' + 3 E'$;
   - $\sum \tau_{jk\ell}^4 = A' + 6 C' + 4 D' + 6 E' + F'$.
   Substituting $c^2 = \frac{1-4w}{36}$ ($w := pq \in (0, \frac{1}{4}]$) and $pq(1-2p) = 6pq c$ into $Q_4 = pq(\frac{1}{2}c^2(A'+8B'+18C') - 3c^2(A'+2B'+6C'+2D'+3E') + \frac{1-6w}{24}(A'+6C'+4D'+6E'+F'))$ gives (4.6):
   - coeff. of $A'$: $-\frac{5(1-4w)}{72} + \frac{3(1-6w)}{72} = -\frac{1-w}{36}$;
   - coeff. of $B'$: $-2\frac{1-4w}{36} = -\frac{1-4w}{18} \le 0$;
   - coeff. of $C'$: $-9\frac{1-4w}{36} + \frac{1-6w}{4} = -\frac{w}{2} < 0$;
   - coeff. of $D'$: $-6\frac{1-4w}{36} + \frac{1-6w}{6} = -\frac{w}{3}$;
   - coeff. of $E'$: $-9\frac{1-4w}{36} + \frac{1-6w}{4} = -\frac{w}{2} < 0$;
   - coeff. of $F'$: $\frac{1-6w}{24} \le \frac{1}{24}$.
   Finally, for every real $x$ and $\bar{s}$, AM-GM gives $|\bar{s} x^3| = |x^2|\cdot|\bar{s} x| \le \frac{1}{6}x^4 + \frac{3}{2}\bar{s}^2 x^2$, so $|D'| \le \frac{1}{6}A' + \frac{3}{2}E'$, hence $-\frac{w}{3}D' - \frac{w}{2}E' \le \frac{w}{18}A'$. Combining with $-\frac{1-w}{36}A'$ gives $-\frac{1-3w}{36}A' \le -\frac{1}{144}A'$ (since $w \le \frac{1}{4}$), and dropping the non-positive $B', C'$ terms yields (4.7). $\square$

---

### 4.3 Uniform Strong Convexity of $V_\Gamma = -\log|G_\Gamma|$ on $\mathcal{N}_0$

**Lemma 4.3 (Strong Convexity on $\mathcal{N}_0$).**
Let $\mathcal{N}_0 := \{(\hat{t}, \hat{u}, \hat{v}, \bar{s}) \in H_{0,\delta}^3\times\mathbb{R} : \hat{t}_1 < \dots < \hat{t}_\delta,\; \hat{u}_1 < \dots < \hat{u}_\delta,\; \hat{v}_1 < \dots < \hat{v}_\delta,\; \|\hat{t}\|_\infty, \|\hat{u}\|_\infty, \|\hat{v}\|_\infty, |\bar{s}| < 8r = \frac{\rho_0}{4}\}$, and set $V_\Gamma := -\log|G_\Gamma|$ on $\mathcal{N}_0$. There exist absolute constants $\rho_1 \in (0, 10^{-3}]$ and $K_0 \ge 1$ such that for all $\rho_0 \le \rho_1$ and all $p \in (0, 1)$, $\delta \ge 2$ with $pq\delta \ge K_0$,
$$\nabla^2 V_\Gamma \succeq \frac{pq}{4}\,\mathrm{diag}\!\left(\delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^2 I_{H_{0,\delta}},\; \delta^3\right) \qquad \text{on } \mathcal{N}_0. \tag{4.8}$$

**Proof.** Decompose $V_\Gamma = V_{\Gamma,\mathrm{Bern}} + \sum_{s=1}^3 (V_{\Gamma,\mathrm{Vand}}^{(s)} + V_{\Gamma,\mathrm{Jac}}^{(s)})$ and take the second directional derivative $\partial_w^2$ along any $w = (w^{(1)}, w^{(2)}, w^{(3)}, w^{(0)}) \in H_{0,\delta}^3 \times \mathbb{R}$, setting $Q(w) := \delta^2(\|w^{(1)}\|_2^2 + \|w^{(2)}\|_2^2 + \|w^{(3)}\|_2^2) + \delta^3(w^{(0)})^2$.

1. **Bernoulli part $V_{\Gamma,\mathrm{Bern}} = -\sum_{j,k,\ell}\mathrm{Re}\log F_p(z_{jk\ell})$:** Here $z_{jk\ell} = \tau_{jk\ell} + i\tilde{\eta}_{jk\ell}$ with $|\tau_{jk\ell}| \le \rho_0$, $|\tilde{\eta}_{jk\ell}| \le 3\rho_0^2$, so $|z_{jk\ell}| \le 2\rho_0 < \frac{1}{4}$. Write $\dot{\tau} = w^{(1)}_j + w^{(2)}_k + w^{(3)}_\ell + w^{(0)}$ ($\ddot{\tau} = 0$), $\dot{\eta} = \partial_w\tilde{\eta}_{jk\ell}$, $\ddot{\eta} = \partial_w^2\tilde{\eta}_{jk\ell}$. From (4.4),
   $$\dot{\eta} = -2c\left(\hat{t}_j w^{(1)}_j + \hat{u}_k w^{(2)}_k + \hat{v}_\ell w^{(3)}_\ell + \frac{2}{\delta}(\langle\hat{t},w^{(1)}\rangle + \langle\hat{u},w^{(2)}\rangle + \langle\hat{v},w^{(3)}\rangle)\right),$$
   $$\ddot{\eta} = -2c\left((w^{(1)}_j)^2 + (w^{(2)}_k)^2 + (w^{(3)}_\ell)^2 + \frac{2}{\delta}(\|w^{(1)}\|_2^2 + \|w^{(2)}\|_2^2 + \|w^{(3)}\|_2^2)\right).$$
   Using $|\hat{t}_j| \le \frac{\rho_0}{4}$, $|\langle\hat{t}, w^{(1)}\rangle|^2 \le \frac{\delta\rho_0^2}{16}\|w^{(1)}\|_2^2$, and $|c| \le \frac{1}{6}$, Cauchy–Schwarz gives $\sum_{j,k,\ell}\dot{\eta}^2 \le \rho_0^2 Q(w)$ and $\sum_{j,k,\ell}|\ddot{\eta}| \le Q(w)$. Using $\log F_p(z) = -\frac{pq}{2}z^2 + E_3(z)$ and Lemma 2.2(3) ($|E'_3(z)| \le 128 pq\rho_0^2$, $|E''_3(z)| \le 128 pq\rho_0$),
   $$\partial_w^2 V_{\Gamma,\mathrm{Bern}} = \sum_{j,k,\ell}\left(pq\dot{\tau}^2 - pq(\dot{\eta}^2 + \tilde{\eta}\ddot{\eta}) - \mathrm{Re}\big(E''_3(z)(\dot{\tau}+i\dot{\eta})^2 + i E'_3(z)\ddot{\eta}\big)\right) \ge pq\left(1 - 300\rho_0 - 200\rho_0^2\right)Q(w) \ge \frac{pq}{2}\,Q(w)$$
   for all $\rho_0 \le 10^{-3}$.
2. **Deformed Vandermonde part $V_{\Gamma,\mathrm{Vand}}(\hat{t})$:** By $|\sin(A+iB)|^2 = \sin^2 A + \sinh^2 B$,
   $$V_{\Gamma,\mathrm{Vand}}(\hat{t}) = -\sum_{a<b}\log\!\left(4\sin^2\frac{\hat{t}_b-\hat{t}_a}{2}\right) + \sum_{a<b} f_c(\hat{t}_a, \hat{t}_b),$$
   where $f_c(x, y) := -\log\!\left(1 + c^2(x+y)^2 \left(\frac{\sinh(\frac{c}{2}(y^2-x^2))}{\frac{c}{2}(y^2-x^2)}\right)^2 \left(\frac{(y-x)/2}{\sin((y-x)/2)}\right)^2\right)$. The first sum has $\nabla^2 \succeq 0$. Since $\frac{\sinh w}{w}$ and $\frac{u}{\sin u}$ are real-analytic and positive on $|w|, |u| \le \frac{1}{4}$, $f_c(x, y)$ is $C^\infty$ on $[-\frac{1}{8}, \frac{1}{8}]^2$ (including the diagonal $x = y$) with all second partial derivatives bounded uniformly in $|c| \le \frac{1}{6}$ by an absolute constant $L_0 \le 4$. Hence $\partial_w^2 \sum_{a<b} f_c(\hat{t}_a, \hat{t}_b) \ge -2 L_0 \delta \|w^{(1)}\|_2^2$.
3. **Jacobian part $V_{\Gamma,\mathrm{Jac}}(\hat{t}) = -\log|\det(I_\delta + iM(\hat{t}))| = -\mathrm{Re}\,\mathrm{tr}\log(I_\delta + iM(\hat{t}))$:** Since $\|M(\hat{t})\|_{\mathrm{op}} \le 2\rho_0 < \frac{1}{4}$, the power series $\log(I_\delta + iM)$ converges absolutely, $\|(I_\delta + iM)^{-1}\|_{\mathrm{op}} \le \frac{1}{1 - 2\rho_0} < \frac{4}{3}$, and $A := \partial_w M(\hat{t})$ is a constant real matrix with $A_{jk} = -2c w^{(1)}_j\delta_{jk} + \frac{2c}{\delta}(w^{(1)}_j - 2w^{(1)}_k)$ and $\|A\|_F^2 \le 2\|w^{(1)}\|_2^2$ (by the same $D + R$ split as in Lemma 4.1(3)). By Jacobi's formula (with $\partial_w A = 0$), $\partial_w \mathrm{tr}\log(I + iM) = \mathrm{tr}((I + iM)^{-1}(iA))$ and $\partial_w^2 \mathrm{tr}\log(I + iM) = -\mathrm{tr}((I+iM)^{-1}(iA)(I+iM)^{-1}(iA)) = \mathrm{tr}(((I+iM)^{-1}A)^2)$. Hence, by Cauchy–Schwarz on Frobenius norm,
   $$|\partial_w^2 V_{\Gamma,\mathrm{Jac}}| = \left|\mathrm{Re}\,\mathrm{tr}\!\left(\big((I_\delta + iM)^{-1}A\big)^2\right)\right| \le \|(I_\delta + iM)^{-1}A\|_F^2 \le \|(I_\delta + iM)^{-1}\|_{\mathrm{op}}^2 \|A\|_F^2 \le \left(\frac{4}{3}\right)^2\cdot 2\|w^{(1)}\|_2^2 \le 4\|w^{(1)}\|_2^2.$$

Summing (1)–(3) yields $\partial_w^2 V_\Gamma \ge (\frac{pq}{2} - \frac{2L_0\delta + 4}{\delta^2})Q(w) \ge \frac{pq}{4}Q(w)$ whenever $pq\delta \ge K_0 := 8L_0 + 16$. $\square$

---

### 4.4 Moment Bounds and Brascamp–Lieb Phase Variance $\mathbb{E}_{\mu_\Gamma}[\Phi_\Gamma^2] \le \frac{C_\Phi}{(pq)^3\delta}$

**Lemma 4.4 (Deformed Moments and Phase Concentration).**
Assume $\rho_0 \le \rho_2 \le \rho_1$ (a small absolute constant) and $pq\delta \ge K_0$. Let $\mu_\Gamma$ be the probability measure proportional to $|G_\Gamma| = e^{-V_\Gamma}$ on $\mathcal{N}_0$, and let $\Phi_\Gamma := \mathrm{arg}(G_\Gamma)$ on $\mathcal{N}_0$ (continuous principal branch with $\Phi_\Gamma(0) = 0$). Then:
1. For $q \in \{1, 2, 3, 4\}$, there exist absolute constants $B_1, B_2, B_3, B_4 > 0$ such that
   $$\mathbb{E}_{\mu_\Gamma}\!\left[T_{2q} + U_{2q} + V_{2q} + \delta\bar{s}^{2q}\right] \le \frac{B_q}{(pq)^q \delta^{q-1}}, \tag{4.9}$$
   and furthermore $\mathbb{E}_{\mu_\Gamma}[T_2^2] \le \frac{B'}{(pq)^2}$, $\mathbb{E}_{\mu_\Gamma}[T_2^4] \le \frac{B'}{(pq)^4}$, $\mathbb{E}_{\mu_\Gamma}[T_4^2] \le \frac{B'}{(pq)^4\delta^2}$ (and same for $U, V$), and $\mathbb{E}_{\mu_\Gamma}[\bar{s}^2] \le \frac{4}{pq\delta^3}$, $\mathbb{E}_{\mu_\Gamma}[\bar{s}^4] \le \frac{80}{(pq)^2\delta^6}$, $\mathbb{E}_{\mu_\Gamma}[\bar{s}^8] \le \frac{B'}{(pq)^4\delta^{12}}$.
2. There exists an absolute constant $C_\Phi > 0$ such that $\mathbb{E}_{\mu_\Gamma}[\Phi_\Gamma] = 0$ and
   $$\mathbb{E}_{\mu_\Gamma}[\Phi_\Gamma^2] = \mathrm{Var}_{\mu_\Gamma}(\Phi_\Gamma) \le \frac{C_\Phi}{(pq)^3 \delta}. \tag{4.10}$$
   Consequently, setting $C_0 := \max\!\left(2 K_0,\; 4 C_\Phi^{1/3}\right)$, whenever $C_0\delta^{5/3} \le m \le \delta^2 - C_0\delta^{5/3}$ (so $pq \ge \frac{C_0}{2}\delta^{-1/3}$ and $(pq)^3\delta \ge 8 C_\Phi$), we have $\mathbb{E}_{\mu_\Gamma}[\Phi_\Gamma^2] \le \frac{1}{8}$ and hence
   $$\mathrm{Re}\!\left(\frac{1}{(\delta!)^3}\int_{\mathcal{N}(r)} G_\Gamma\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}\right) \ge \frac{3}{4}\,I_{\Gamma,\mathrm{in}}, \qquad I_{\Gamma,\mathrm{in}} := \frac{1}{(\delta!)^3}\int_{\mathcal{N}(r)} |G_\Gamma|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}. \tag{4.11}$$

**Proof.**
1. **Integration-by-parts induction for $q = 1, 2, 3, 4$:** Use the exact same vector field $W^{(q)} = (W^{(q)}(\hat{t}), W^{(q)}(\hat{u}), W^{(q)}(\hat{v}), \bar{s}^{2q-1})$ as in Step 3.2. On $\hat{t}_a = \hat{t}_b$, $\eta_a = \eta_b$ so $\theta_a = \theta_b$ and $e^{-V_\Gamma} = |G_\Gamma| = 0$ identically; on the outer faces $\|\hat{t}\|_\infty = 8r$ and $|\bar{s}| = 8r$, $W^{(q)}\cdot n \ge 0$. Thus $\mathbb{E}_{\mu_\Gamma}[\langle W^{(q)}, \nabla V_\Gamma\rangle] \le (2q-1)\mathbb{E}_{\mu_\Gamma}[T_{2q-2} + U_{2q-2} + V_{2q-2} + \bar{s}^{2q-2}]$.
   - *Vandermonde part:* The real part obeys (3.2), contributing $\ge -(2q-1)\delta(T_{2q-2} + U_{2q-2} + V_{2q-2})$. For $\sum_{a<b} f_c(\hat{t}_a, \hat{t}_b)$, since $f_c$ is even in $(x, y) \mapsto (-x, -y)$ with $\nabla f_c(0, 0) = 0$ and bounded $C^2$ norm $L_0$, $|\partial_x f_c(x, y)| \le L_0(|x| + |y|)$, so $|\langle W^{(q)}(\hat{t}), \nabla \sum f_c\rangle| \le C L_0\delta T_{2q} \le \frac{pq}{20}\delta^2 T_{2q}$ (by Hölder and $pq\delta \ge K_0$, enlarging $K_0$ if needed).
   - *Jacobian part:* Since $(I + iM)^{-1} = (I - iM)(I + M^2)^{-1}$ holds for every real matrix with $\|M\|_{\mathrm{op}} < \frac{1}{4}$ (as $I+iM$ commutes with $I-iM$), we have $i(I+iM)^{-1} = (M + iI)(I+M^2)^{-1}$, so $\partial_w V_{\Gamma,\mathrm{Jac}} = -\mathrm{Re}(i\,\mathrm{tr}((I+iM)^{-1}A_w)) = -\mathrm{tr}(B A_w)$ where $B := (I+M^2)^{-1}M$ is real and satisfies $\|B\|_F \le \frac{16}{15}\|M\|_F \le 2\sqrt{T_2}$. For $w = W^{(q)}(\hat{t})$, $(A_w)_{ba} = -2c W^{(q)}_b\delta_{ba} + \frac{2c}{\delta}(W^{(q)}_b - 2W^{(q)}_a)$, so
     $$|\langle W^{(q)}(\hat{t}), \nabla V_{\Gamma,\mathrm{Jac}}\rangle| = |\mathrm{tr}(B A_w)| \le \frac{1}{3}\sum_{a=1}^\delta |B_{aa}||W^{(q)}_a| + \frac{1}{3\delta}\sum_{a,b=1}^\delta |B_{ab}|(|W^{(q)}_b| + 2|W^{(q)}_a|).$$
     Applying Hölder's inequality with dual exponents $(2q, \frac{2q}{2q-1})$ and using $(\sum |B_{ab}|^{2q})^{1/(2q)} \le \|B\|_F \le 2\sqrt{T_2} \le 2\delta^{(q-1)/(2q)} T_{2q}^{1/(2q)}$ and $(\sum_a |W^{(q)}_a|^{2q/(2q-1)})^{(2q-1)/(2q)} \le 2 T_{2q}^{(2q-1)/(2q)}$ yields $|\langle W^{(q)}(\hat{t}), \nabla V_{\Gamma,\mathrm{Jac}}\rangle| \le 8\sqrt{\delta}\,T_{2q} \le \frac{pq}{20}\delta^2 T_{2q}$.
   - *Bernoulli part:* Writing $-\mathrm{Re}\log F_p(z) = \frac{pq}{2}(\tau^2 - \tilde{\eta}^2) - \mathrm{Re}\,E_3(z)$ with $E_3(z) = -\frac{i}{6}pq(1-2p)z^3 + E_4(z)$ ($|E'_3(z)| \le 32pq|z|^2$, $|E'_4(z)| \le C_4 pq|z|^3$ by Lemma 2.2(3)), the leading quadratic term $\frac{pq}{2}\sum\tau_{jk\ell}^2$ gives $\langle W^{(q)}, \nabla\frac{pq}{2}\sum\tau^2\rangle = pq\delta^2(T_{2q} + U_{2q} + V_{2q} + \delta\bar{s}^{2q})$. For the remaining terms, differentiating $-\mathrm{Re}\,E_3(z_{j'k\ell})$ with respect to $\hat{t}_j$ gives $-\mathrm{Re}(E'_3(z_{j'k\ell})(\delta_{j'j} + i\partial_{\hat{t}_j}\tilde{\eta}_{j'k\ell}))$; since $E'_3(z) = -\frac{i}{2}pq(1-2p)z^2 + E'_4(z)$ and the real part of the derivative of the cubic term satisfies $-\mathrm{Re}(-\frac{i}{2}pq(1-2p)(\tau + i\tilde{\eta})^2) = -pq(1-2p)\tau\tilde{\eta}$ (as $\tau^2 - \tilde{\eta}^2$ is real), every partial derivative of $-\frac{pq}{2}\sum\tilde{\eta}^2 - \sum\mathrm{Re}\,E_3(z)$ with respect to $\hat{t}_j$ is bounded in absolute value by
     $$C\,pq\left(\sum_{k,\ell}\big(|\tau_{jk\ell}||\tilde{\eta}_{jk\ell}| + |\tau_{jk\ell}|^3 + |\tilde{\eta}_{jk\ell}|^3\big) + |\hat{t}_j|\sum_{k,\ell}(\tau_{jk\ell}^2 + |\tilde{\eta}_{jk\ell}|) + \frac{|\hat{t}_j|}{\delta}\sum_{j',k,\ell}(\tau_{j'k\ell}^2 + |\tilde{\eta}_{j'k\ell}|)\right).$$
     Since $|\tau_{jk\ell}| \le \rho_0$, $|\tilde{\eta}_{jk\ell}| \le 3\rho_0^2$, and $T_2, U_2, V_2, \delta\bar{s}^2 \le \delta\rho_0^2$, every summand inside $\sum_{k,\ell}(\cdots)$ is bounded by $C'\rho_0^2(|\hat{t}_j| + |\hat{u}_k| + |\hat{v}_\ell| + |\bar{s}|)$ and the last two terms are bounded by $C'\rho_0^2\delta^2|\hat{t}_j|$. Multiplying by $|W^{(q)}_j| \le |\hat{t}_j|^{2q-1} + \frac{1}{\delta}\sum_a|\hat{t}_a|^{2q-1}$, summing over $j \in [\delta]$, and applying Hölder's inequality with dual exponents $(\frac{2q}{2q-1}, 2q)$ (so $\delta(\sum_j |\hat{t}_j|^{2q-1})(\sum_k |\hat{u}_k|) \le \delta\cdot \delta^{\frac{1}{2q}}T_{2q}^{\frac{2q-1}{2q}}\cdot \delta^{\frac{2q-1}{2q}}U_{2q}^{\frac{1}{2q}} \le \delta^2(T_{2q} + U_{2q})$ and $\delta^2|\bar{s}|\sum_j |\hat{t}_j|^{2q-1} \le \delta^2(\delta\bar{s}^{2q})^{\frac{1}{2q}}T_{2q}^{\frac{2q-1}{2q}} \le \delta^2(T_{2q} + \delta\bar{s}^{2q})$) bounds the entire Bernoulli error (across all four directions) by $C''_q pq\rho_0^2\delta^2(T_{2q} + U_{2q} + V_{2q} + \delta\bar{s}^{2q}) \le \frac{pq}{4}\delta^2(T_{2q} + U_{2q} + V_{2q} + \delta\bar{s}^{2q})$ for $\rho_0 \le \rho_2$.
   Combining all three pieces leaves $\ge \frac{pq}{2}\delta^2 \mathbb{E}_{\mu_\Gamma}[T_{2q}+U_{2q}+V_{2q}+\delta\bar{s}^{2q}] \le 2(2q-1)\delta\mathbb{E}_{\mu_\Gamma}[T_{2q-2}+U_{2q-2}+V_{2q-2}+\delta\bar{s}^{2q-2}]$ (with $q=1$ RHS $\le 3\delta^2$), which by induction for $q = 1, 2, 3, 4$ immediately yields (4.9).
   - *Higher product/scalar moments via Lemma 2.4 ($\kappa_0 = \frac{pq}{4}$):*
     - $\mathrm{Var}_{\mu_\Gamma}(T_2) \le \frac{16}{pq\delta^2}\mathbb{E}[T_2] \implies \mathbb{E}[T_2^2] \le \frac{B'}{(pq)^2}$.
     - $\mathrm{Var}_{\mu_\Gamma}(T_2^2) \le \frac{64}{pq\delta^2}\mathbb{E}[T_2^3] \le \frac{64}{pq\delta^2}(\mathbb{E}[T_2^2]\mathbb{E}[T_2^4])^{1/2}$, so $X := \mathbb{E}[T_2^4]$ satisfies $X \le (\mathbb{E}[T_2^2])^2 + \frac{64}{pq\delta^2}(\mathbb{E}[T_2^2])^{1/2} X^{1/2} \implies \mathbb{E}[T_2^4] \le \frac{B'}{(pq)^4}$.
     - $\mathrm{Var}_{\mu_\Gamma}(T_4) \le \frac{4}{pq\delta^2}\mathbb{E}[16 T_6] \le \frac{64 B_3}{(pq)^4\delta^4}$, so $\mathbb{E}[T_4^2] = (\mathbb{E}[T_4])^2 + \mathrm{Var}_{\mu_\Gamma}(T_4) \le \frac{B'}{(pq)^4\delta^2}$.
     - Since $\mathbb{E}_{\mu_\Gamma}[\bar{s}] = 0$ by Lemma 4.1(3), iterating Lemma 2.4 on $\bar{s}$, $\bar{s}^2$, and $\bar{s}^4$ gives $\mathbb{E}[\bar{s}^2] \le \frac{4}{pq\delta^3}$, $\mathbb{E}[\bar{s}^4] \le \frac{80}{(pq)^2\delta^6}$, and $\mathbb{E}[\bar{s}^8] \le \frac{B'}{(pq)^4\delta^{12}}$.

2. **Phase variance bound (4.10):** By Lemma 4.1(3), $|G_\Gamma|$ is invariant and $\Phi_\Gamma$ flips sign under $(\hat{t}, \hat{u}, \hat{v}, \bar{s}) \mapsto (-\hat{t}_{\mathrm{rev}}, -\hat{u}_{\mathrm{rev}}, -\hat{v}_{\mathrm{rev}}, -\bar{s})$, so $\mathbb{E}_{\mu_\Gamma}[\Phi_\Gamma] = 0$. Write $\Phi_\Gamma = \Phi_{\mathrm{Bern}} + \sum_{s=1}^3(\Phi_{\mathrm{Vand}}^{(s)} + \Phi_{\mathrm{Jac}}^{(s)})$. By Lemma 2.4 ($\kappa_0 = \frac{pq}{4}$) and $(a_1+\dots+a_7)^2 \le 7\sum a_i^2$, it suffices to bound $\frac{1}{pq}\mathbb{E}_{\mu_\Gamma}[\delta^{-2}\|\nabla_{\hat{t},\hat{u},\hat{v}}\Phi_\bullet\|_2^2 + \delta^{-3}(\partial_{\bar{s}}\Phi_\bullet)^2]$ for each piece:
   - **$\Phi_{\mathrm{Jac}}(\hat{t}) = \mathrm{Im}\,\mathrm{tr}\log(I_\delta + iM(\hat{t}))$:** For any unit vector $w \in H_{0,\delta}$, $A := \partial_w M(\hat{t})$ is real with $\mathrm{tr}(A) = 0$ and $\|A\|_F \le \sqrt{2}$. Since $\mathrm{Im}(i(I+iM)^{-1}) = (I+M^2)^{-1}$ and $\mathrm{tr}(A) = 0$,
     $$|\partial_w \Phi_{\mathrm{Jac}}| = \left|\mathrm{tr}\!\left((I+M^2)^{-1}A\right)\right| = \left|\mathrm{tr}\!\left(\big((I+M^2)^{-1} - I\big)A\right)\right| = \left|\mathrm{tr}\!\left((I+M^2)^{-1}M^2 A\right)\right| \le \frac{16}{15}\|M^2\|_F \|A\|_F \le 2\|M^2\|_F.$$
     Splitting $M = D + R$ with $D = \mathrm{diag}(-2c\hat{t}_j)$ and $R_{jk} = \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$ ($\|D\|_F^2 = 4c^2 T_2$, $\|R\|_F^2 = \frac{20c^2}{\delta}T_2$, $\|D^2\|_F^2 = 16c^4 T_4$), submultiplicativity gives
     $$\|M^2\|_F^2 = \|D^2 + DR + RD + R^2\|_F^2 \le 4\left(\|D^2\|_F^2 + 2\|D\|_F^2\|R\|_F^2 + \|R\|_F^4\right) \le 4\left(16c^4 T_4 + \frac{160c^4}{\delta}T_2^2 + \frac{400c^4}{\delta^2}T_2^2\right) \le 16 T_4$$
     (using $T_2^2 \le \delta T_4$ and $c^4 \le 6^{-4}$). Hence $\|\nabla_{\hat{t}}\Phi_{\mathrm{Jac}}\|_2^2 \le 64 T_4$ and
     $$\frac{1}{pq\delta^2}\mathbb{E}_{\mu_\Gamma}[\|\nabla_{\hat{t}}\Phi_{\mathrm{Jac}}\|_2^2] \le \frac{64}{pq\delta^2}\mathbb{E}_{\mu_\Gamma}[T_4] \le \frac{64 B_2}{(pq)^3\delta^3} \le \frac{C_1}{(pq)^3\delta}.$$
   - **$\Phi_{\mathrm{Vand}}(\hat{t}) = \sum_{1\le a < b\le\delta} \mathrm{arg}(4\sin^2\frac{\theta_b - \theta_a}{2})$:** Set $z_{ab} := \frac{\hat{t}_b - \hat{t}_a}{2} \ge 0$ and $\alpha_{ab} := -c(\hat{t}_a + \hat{t}_b)$, so $\frac{\theta_b - \theta_a}{2} = z_{ab}(1 + i\alpha_{ab})$. Since $\frac{\sin w}{w}$ is entire and nonvanishing on $|w| \le \frac{1}{2}$,
     $$\mathrm{arg}\!\left(4\sin^2\frac{\theta_b - \theta_a}{2}\right) = 2\alpha_{ab} + \psi(z_{ab}, \alpha_{ab}), \qquad \psi(z, \alpha) := 2(\arctan\alpha - \alpha) + 2\,\mathrm{arg}\!\left(\frac{\sin(z(1+i\alpha))}{z(1+i\alpha)}\right),$$
     which is $C^\infty$ on the closed domain $|z|, |\alpha| \le \frac{1}{4}$ (including $z = 0$!). Summing the linear term gives $\sum_{a<b} 2\alpha_{ab} = -2c(\delta - 1)\sum_a \hat{t}_a = 0$ identically! Since $\psi(z, 0) \equiv 0$, $\psi(z, -\alpha) = -\psi(z, \alpha)$, $\psi(-z, \alpha) = \psi(z, \alpha)$, and $\partial_\alpha \psi(0, 0) = 0$, Taylor's theorem gives $|\partial_z\psi| \le C_v |z||\alpha|$ and $|\partial_\alpha\psi| \le C_v(z^2 + \alpha^2)$. Hence $|\partial_{\hat{t}_j}\Phi_{\mathrm{Vand}}| \le C'_v \sum_{b\neq j}(\hat{t}_j^2 + \hat{t}_b^2) \le C'_v(\delta\hat{t}_j^2 + T_2)$, so
     $$\frac{1}{pq\delta^2}\mathbb{E}_{\mu_\Gamma}[\|\nabla_{\hat{t}}\Phi_{\mathrm{Vand}}\|_2^2] \le \frac{2(C'_v)^2}{pq\delta^2}\mathbb{E}_{\mu_\Gamma}[\delta^2 T_4 + \delta T_2^2] \le \frac{C_2}{(pq)^3\delta}.$$
   - **$\Phi_{\mathrm{Bern}} = \sum_{j,k,\ell}\mathrm{Im}\log F_p(\tau_{jk\ell} + i\tilde{\eta}_{jk\ell})$:** By Lemma 2.2(3) and Lemma 4.2(1) (exact cubic cancellation (4.5)),
     $$\Phi_{\mathrm{Bern}} = -\frac{pq(1-2p)}{6}\delta^3\bar{s}^3 + \sum_{j,k,\ell=1}^\delta \left(\frac{pq(1-2p)}{2}\tau_{jk\ell}\tilde{\eta}_{jk\ell}^2 + \frac{pq(1-6pq)}{6}(\tau_{jk\ell}^3\tilde{\eta}_{jk\ell} - \tau_{jk\ell}\tilde{\eta}_{jk\ell}^3) + \mathrm{Im}\,R_5(\tau_{jk\ell} + i\tilde{\eta}_{jk\ell})\right).$$
     Using $|\tilde{\eta}_{jk\ell}| \le \hat{t}_j^2 + \hat{u}_k^2 + \hat{v}_\ell^2 + \frac{2}{\delta}(T_2+U_2+V_2)$ and $\frac{\partial\tilde{\eta}_{j'k\ell}}{\partial\hat{t}_j} = -2c\hat{t}_j\delta_{j'j} - \frac{4c}{\delta}\hat{t}_j$, direct differentiation of every term (with $|R'_5(z)| \le 2048 pq|z|^4$ and $|\hat{t}_j| \le \rho_0 \le 1$) gives an absolute constant $C_b$ such that
     $$\left|\frac{\partial\Phi_{\mathrm{Bern}}}{\partial\hat{t}_j}\right| \le C_b\, pq\Big(\delta^2\hat{t}_j^4 + \delta(T_2+U_2+V_2)\hat{t}_j^2 + \delta(T_4+U_4+V_4) + (T_2+U_2+V_2)^2 + \delta|\hat{t}_j|(|T_3|+|U_3|+|V_3|) + \delta|\hat{t}_j||\bar{s}|(T_2+U_2+V_2) + \delta^2|\hat{t}_j||\bar{s}|^3 + \delta^2\bar{s}^2\hat{t}_j^2 + \delta\bar{s}^2(T_2+U_2+V_2) + \delta^2\bar{s}^4\Big),$$
     $$\left|\frac{\partial\Phi_{\mathrm{Bern}}}{\partial\bar{s}}\right| \le C_b\, pq\Big(\delta^3\bar{s}^2 + \delta^2(T_4+U_4+V_4) + \delta(T_2+U_2+V_2)^2 + \delta^2|\bar{s}|(|T_3|+|U_3|+|V_3|) + \delta^2\bar{s}^2(T_2+U_2+V_2) + \delta^3\bar{s}^4\Big).$$
     Squaring, summing over $j \in [\delta]$, dividing by $pq\delta^2$ (resp. $pq\delta^3$), and applying the moment bounds in part (1) — using Cauchy–Schwarz and Hölder on cross terms (e.g., $\mathbb{E}[(T_2+U_2+V_2)^2 T_4] \le (\mathbb{E}[(T_2+U_2+V_2)^4]\mathbb{E}[T_4^2])^{1/2} \le \frac{C}{(pq)^4\delta}$, $T_3^2 \le T_2 T_4 \implies \mathbb{E}[T_2 U_3^2] \le (\mathbb{E}[T_2^4]\mathbb{E}[U_2^4])^{1/4}(\mathbb{E}[U_4^2])^{1/2} \le \frac{C}{(pq)^4\delta}$, and $\mathbb{E}[T_2\bar{s}^2(T_2+U_2+V_2)^2] \le (\mathbb{E}[T_2^4])^{1/4}(\mathbb{E}[\bar{s}^8])^{1/4}(\mathbb{E}[(T_2+U_2+V_2)^4])^{1/2} \le \frac{C}{(pq)^4\delta^3}$) — shows that **every** term is bounded by $\frac{C}{(pq)^3\delta}$. Summing all contributions gives (4.10), and $\cos\Phi_\Gamma \ge 1 - \frac{1}{2}\Phi_\Gamma^2$ gives (4.11). $\square$

---

### 4.5 Lower Bound on $I_{\Gamma,\mathrm{in}}$ and Tail Domination on $\mathcal{U}_{2a} \sqcup \mathcal{U}_{2b}$

**Lemma 4.5 (Lower Bound and Global Tail Domination on $\Gamma$).**
There exist absolute constants $\rho_0 \in (0, \rho_2]$, $C_0 \ge 1$, and $\delta_2 \in \mathbb{N}$ such that for all $\delta \ge \delta_2$ and all integers $m$ with $C_0\delta^{5/3} \le m \le \delta^2 - C_0\delta^{5/3}$:
1. *(Lower bound on $I_{\Gamma,\mathrm{in}}$)*
   $$I_{\Gamma,\mathrm{in}} \ge \frac{1}{2}\exp\!\left(-C_{\mathrm{base}}\frac{\delta}{pq}\right) M(\delta, pq). \tag{4.12}$$
2. *(Tail domination)*
   $$J_{\Gamma,\mathrm{out}} := \frac{1}{(\delta!)^3}\int_{\mathbb{T}^{3\delta}\setminus\mathcal{N}(r)} |G_\Gamma(t,u,v)|\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}} \le \frac{1}{4}\,I_{\Gamma,\mathrm{in}}. \tag{4.13}$$

**Proof.**
1. **Lower bound (4.12):** On $\mathcal{N}(r)$:
   - $|\Delta(e^{i\theta})\Delta(e^{-i\theta})| = \prod_{a<b}(4\sin^2\frac{\hat{t}_b-\hat{t}_a}{2} + 4\sinh^2\frac{\eta_b-\eta_a}{2}) \ge |\Delta(e^{i\hat{t}})|^2 \ge |\Delta(\hat{t})|^2 e^{-\frac{\delta}{10}T_2}$.
   - Since $\|M(\hat{t})\|_{\mathrm{op}} \le 2\rho_0 < \frac{1}{4}$ and $\|M(\hat{t})\|_F^2 \le 2 T_2$, the convergent power series $\log|\det(I_\delta + iM)| = \mathrm{Re}\,\mathrm{tr}\log(I_\delta + iM) = \sum_{m=1}^\infty \frac{(-1)^{m-1}}{2m}\mathrm{tr}(M^{2m})$ satisfies $|\log|\det(I_\delta + iM)|| \le \sum_{m=1}^\infty \frac{1}{2m}\|M\|_F^2(2\rho_0)^{2m-2} \le \|M\|_F^2 \le 2 T_2$, whence $|\det(I_\delta + iM(\hat{t}))| \ge e^{-2 T_2}$ (absorbed into $e^{-\frac{\delta}{10}T_2}$ and $C_{\mathrm{base}}\frac{\delta}{pq}$).
   - By Lemma 2.2(3), on $|z| \le 2\rho_0$, $\mathrm{Re}\log F_p(\tau + i\tilde{\eta}) \ge -\frac{pq}{2}\tau^2 - C_4 pq(\tau^4 + \tilde{\eta}^2)$, so summing over $(j,k,\ell)$ gives $\sum \log|F_p| \ge -\frac{pq}{2}(\delta^2(T_2+U_2+V_2) + \delta^3\bar{s}^2) - C'_4 pq(\delta^2(T_4+U_4+V_4) + \delta^3\bar{s}^4)$ (using $T_2^2 \le \delta T_4$ and $T_2 U_2 \le \frac{\delta}{2}(T_4+U_4)$).
   Restricting to the exact same GUE event $\mathcal{B} \subset \mathcal{N}(r)$ as in Step 3.4 (which has $\mathbb{P}(\mathcal{B}) > \frac{1}{2}$ by Lemma 2.3(4) and satisfies $\|\hat{t}\|_\infty \le 6(pq)^{-1/2}\delta^{-1/4} < 8r$ since $pq\delta^{1/2} \ge \frac{C_0}{2}\delta^{1/6} \to \infty$) immediately gives (4.12).

2. **Upper bound on $\mathcal{U}_{2a}$:** On the entire torus $\mathbb{T}^{3\delta}$, Lemma 4.1(2) gives $|\eta_j| \le \rho_0^2$ (so $|\tilde{\eta}_{jk\ell}| \le 3\rho_0^2 \le \frac{1}{4}$), $|\det(I+iM)|^3 \le e^{9\rho_0\delta}$, and $|\eta_b - \eta_a| \le \frac{1}{2}\rho_0|t_b - t_a|_{\mathbb{T}} \le \frac{\pi}{2}\rho_0|\sin\frac{t_b-t_a}{2}|$, hence $|4\sin^2\frac{\theta_b-\theta_a}{2}| \le (1 + 4\rho_0^2)\cdot 4\sin^2\frac{t_b-t_a}{2}$ and
   $$|\Delta(e^{i\theta})\Delta(e^{-i\theta})| \le e^{2\rho_0^2\delta^2}|\Delta(e^{it})|^2.$$
   On $\mathcal{U}_{2a}$, at least $\frac{\eta_0}{2}\delta^3$ triples have $|t_j + u_k + v_\ell|_{\mathbb{T}} > \frac{r}{4} = \frac{\rho_0}{128}$, where (2.4) gives $\log|F_p|^2 \le 18pq\rho_0^4 - pq\sin^2(\frac{\rho_0}{256}) \le 18pq\rho_0^4 - c_0 pq\rho_0^2$ ($c_0 := 256^{-2}/2$); on all remaining triples, (2.4) gives $\log|F_p|^2 \le 18pq\rho_0^4$. Choosing $\rho_0$ small enough that $18\rho_0^2 \le \frac{\eta_0 c_0}{4}$ (e.g., $\rho_0 := 10^{-8}$ since $\eta_0 = 10^{-6}$!), summing over all $\delta^3$ triples gives $\prod |F_p| \le \exp(-\frac{\eta_0 c_0}{8} pq\rho_0^2\delta^3)$. Integrating $|\Delta(e^{it})\Delta(e^{iu})\Delta(e^{iv})|^2$ over $\mathbb{T}^{3\delta}$ (integral $= (\delta!)^3$) gives
   $$J_{\Gamma, 2a} \le \exp\!\left(9\rho_0\delta + 6\rho_0^2\delta^2 - \frac{\eta_0 c_0}{8}pq\rho_0^2\delta^3\right).$$
   Comparing with (4.12) and (2.11): since $pq\delta \ge \frac{C_0}{2}\delta^{2/3}$, the negative term $-\frac{\eta_0 c_0}{8}pq\rho_0^2\delta^3 = -\Omega(\delta^{8/3})$ dominates $6\rho_0^2\delta^2 + \frac{3}{2}\delta^2\log(pq\delta) + 10\delta^2 + C_{\mathrm{base}}\frac{\delta}{pq}$ (note $\frac{\delta}{pq} = O(\delta^{4/3}) \ll \delta^{8/3}$!), so $J_{\Gamma, 2a} \le \frac{1}{8}I_{\Gamma,\mathrm{in}}$ for all $\delta \ge \delta_2$.

3. **Upper bound on $\mathcal{U}_{2b}$:** Fix any $(S', T', U')$ with $k_i = \delta - r_i \le \eta_0\delta$ and $k = k_1 + k_2 + k_3 \ge 1$ ($\le \delta^k$ choices). On the region $\mathcal{R}(S', T', U')$:
   - *Jacobian:* $|\det(I+iM)|^3 \le e^{9\rho_0\delta}$.
   - *Outlier triples:* On the three disjoint blocks $\overline{S'}\times T\times U$, $S\times\overline{T'}\times U$, $S\times T\times\overline{U'}$ (total size $\ge \frac{4}{5}k\delta^2$), every triple has $|\tau_{jk\ell}|_{\mathbb{T}} > r = \frac{\rho_0}{32}$ and $|\tilde{\eta}_{jk\ell}| \le 3\rho_0^2$, so (2.4) gives (for $\rho_0 \le 10^{-8}$) $\log|F_p|^2 \le 18pq\rho_0^4 - pq\sin^2(\frac{\rho_0}{64}) \le -c_1 pq\rho_0^2$ ($c_1 := 10^{-4}$). On the remaining triples outside $S'\times T'\times U'$ — namely $\overline{S'}\times (T'\times U' \setminus T\times U)$ etc. plus triples with $\ge 2$ outlier indices — there are at most $6\eta_0 k\delta^2 + 3 k^2\delta \le 9\eta_0 k\delta^2$ triples, each with $\log|F_p|^2 \le 18pq\rho_0^4$. Total contribution outside $S'\times T'\times U'$ is at most
     $$\exp\!\left(-\frac{c_1}{4}\,pq\rho_0^2 k\delta^2\right). \tag{4.14}$$
   - *Cluster triples $S'\times T'\times U'$:* Unwrap $S'$ around its unique mean $\bar{t}_{S'}$, so $|\hat{t}_j| \le 6r < \frac{\rho_0}{4}$ for $j \in S'$, $|\bar{s}'| \le 7r < \frac{\rho_0}{4}$, and $h(t_a - t_b) = (t_a - t_b)^2$ for $a, b \in S'$. Splitting (4.2) over $S'$ and $\overline{S'}$ yields $\eta_j(t) = \eta^{\mathrm{cl}}_j(t) + \tilde{\zeta}^{(1)}_j$, where $\eta^{\mathrm{cl}}_j(t) := -c(\hat{t}_j^2 + \frac{2}{r_1}T'_2)$ and
     $$\tilde{\zeta}^{(1)}_j = c\frac{k_1}{\delta}\hat{t}_j^2 + c\frac{(2\delta+r_1)k_1}{r_1\delta^2}T'_2 - c\left(\frac{1}{\delta}\sum_{b\in\overline{S'}} h(t_j-t_b) + \frac{1}{\delta^2}\sum_{a\in S',b\in\overline{S'}} h(t_a-t_b) + \frac{1}{2\delta^2}\sum_{a,b\in\overline{S'}} h(t_a-t_b)\right),$$
     satisfying $|\tilde{\zeta}^{(1)}_j| \le 3\frac{k_1}{\delta}\rho_0^2$. Hence $\tilde{\eta}_{jk\ell} = \eta^{\mathrm{cl}}_{jk\ell} + \tilde{\zeta}_{jk\ell}$ with $|\tilde{\zeta}_{jk\ell}| \le 3\frac{k}{\delta}\rho_0^2$.
     - *Unperturbed cluster sum ($z_0 := \tau_{jk\ell} + i\eta^{\mathrm{cl}}_{jk\ell}$):* Expanding $\mathrm{Re}\log F_p(z_0)$ via (2.8) gives $-\frac{pq}{2}\tau_{jk\ell}^2$, the exact quartic $Q_4$ of Lemma 4.2(2) (which satisfies $Q_4 \le -\frac{pq}{144}A' + \frac{pq}{24}F'$ for arbitrary $r_1, r_2, r_3 \ge 1$!), plus higher real terms of order $\ge 5$ (each containing $\tau^6, \tau^4\eta^{\mathrm{cl}}, \tau^2(\eta^{\mathrm{cl}})^2$, or $(\eta^{\mathrm{cl}})^3$, hence bounded by $C_{\mathrm{rem}}pq\rho_0^2(\tau^4 + (\eta^{\mathrm{cl}})^2)$). Since $\sum \tau^4 \le 10(A' + F')$ and $\sum (\eta^{\mathrm{cl}})^2 \le A'$, for $\rho_0 \le 10^{-8}$ the higher real terms are swallowed by $-\frac{pq}{144}A'$, leaving $\le -\frac{pq}{2}(r_2 r_3 T'_2 + r_1 r_3 U'_2 + r_1 r_2 V'_2) - \frac{pq}{4} r_1 r_2 r_3(\bar{s}')^2$ (with **zero** $\rho_0^2$ loss in the quadratic coefficients!).
     - *Perturbation from $\tilde{\zeta}_{jk\ell}$:* By Lemma 2.2(3) (using $|E'_3(z_0 + is\tilde{\zeta})| \le 32pq(|z_0| + |\tilde{\zeta}|)^2 \le 64pq(|z_0|^2 + \tilde{\zeta}^2)$), $|\mathrm{Re}(\log F_p(z_0 + i\tilde{\zeta}) - \log F_p(z_0))| \le pq|\eta^{\mathrm{cl}}||\tilde{\zeta}| + \frac{pq}{2}\tilde{\zeta}^2 + 64 pq(|z_0|^2 + \tilde{\zeta}^2)|\tilde{\zeta}|$. Summing over $S'\times T'\times U'$ gives at most
       $$C_p\, pq\rho_0^4 k\delta^2 + 400 pq\frac{k}{\delta}\rho_0^2\left(r_2 r_3 T'_2 + r_1 r_3 U'_2 + r_1 r_2 V'_2 + r_1 r_2 r_3 (\bar{s}')^2\right).$$
       The first term is $\le \frac{c_1}{16}pq\rho_0^2 k\delta^2$ (for $\rho_0 \le 10^{-8}$); the second shifts each quadratic coefficient $a_i$ by the factor $(1 - 800\frac{k}{\delta}\rho_0^2)$, inflating the Mehta integrals by at most $(1 - 800\frac{k}{\delta}\rho_0^2)^{-3\delta^2/2} \le e^{2400 k\rho_0^2\delta}$.
   - *Deformed Vandermonde on $S'$ and outliers:* For $a, b \in S'$, splitting (4.2) gives $|\eta_b - \eta_a| \le (\frac{1}{6}|\hat{t}_a + \hat{t}_b| + \frac{k_1\rho_0}{2\delta})|t_b - t_a|$, so $\frac{\sinh^2((\eta_b-\eta_a)/2)}{\sin^2((t_b-t_a)/2)} \le (\hat{t}_a^2 + \hat{t}_b^2) + \frac{k_1^2\rho_0^2}{\delta^2}$, whence
     $$\prod_{a<b\in S'}\left|4\sin^2\frac{\theta_b - \theta_a}{2}\right| \le |\Delta(\hat{t}_{S'})|^2 \exp\!\left(\delta T'_2 + k_1^2\rho_0^2\right).$$
     For pairs with at least one outlier index in $\overline{S'}$, $|4\sin^2\frac{\theta_b-\theta_a}{2}| \le 4 + 4\sinh^2(\rho_0^2) \le 5$, contributing $\le 5^{k_1\delta}$. The factor $e^{\delta T'_2}$ shifts $a_1 = pq r_2 r_3$ to $a_1 - 2\delta \ge a_1(1 - \frac{4}{pq\delta})$, inflating the three Mehta integrals by at most $(1 - \frac{4}{pq\delta})^{-3\delta^2/2} \le e^{12\delta/(pq)}$.
   - *Combining all factors via Lemma 2.3(3):* Integrating out the $k$ outlier angles over $\mathbb{T}^k$ (contributing $(2\pi)^k$), then $(\bar{t}_{S'}, \bar{u}_{T'}, \bar{v}_{U'})$ (note $\frac{pq}{4}$ instead of $\frac{pq}{2}$ in $\bar{s}'$ gives a factor $\sqrt{2}$) and $(\hat{t}_{S'}, \hat{u}_{T'}, \hat{v}_{U'})$ via (2.12) (where $(2\pi)^k\cdot(2\pi)^{-k/2} = (2\pi)^{k/2} \le 3^k$), we obtain
     $$\frac{J_{\Gamma, 2b}}{I_{\Gamma,\mathrm{in}}} \le 2\sqrt{2}\sum_{\substack{0 \le k_1,k_2,k_3 \le \eta_0\delta \\ k = k_1+k_2+k_3 \ge 1}} \exp\!\left((C_{\mathrm{base}} + 12)\frac{\delta}{pq} + 9\rho_0\delta + k\log(3\delta) + k\delta\log(30 e^2 pq\delta) + 2400 k\rho_0^2\delta + k^2\rho_0^2 - \frac{c_1}{8}pq\rho_0^2 k\delta^2\right).$$
     Check every positive term against $\frac{c_1}{8}pq\rho_0^2 k\delta^2$ when $m \in [C_0\delta^{5/3}, \delta^2 - C_0\delta^{5/3}]$ (so $pq \ge \frac{C_0}{2}\delta^{-1/3}$, $pq\delta^2 \ge \frac{C_0}{2}\delta^{5/3}$, and $\frac{\delta}{pq} \le \frac{2}{C_0}\delta^{4/3}$):
     - $(C_{\mathrm{base}} + 12)\frac{\delta}{pq} = O(\delta^{4/3}) \ll \delta^{5/3} \le pq k\delta^2$;
     - $9\rho_0\delta = O(\delta) \ll \delta^{5/3}$;
     - $k\delta\log(30 e^2 pq\delta) + 2400 k\rho_0^2\delta + k^2\rho_0^2 = O(k\delta\log\delta) \ll k\delta^{5/3} \le pq k\delta^2$ (since $k \le 3\eta_0\delta$ and $k^2\rho_0^2 \le 3\eta_0 k\rho_0^2\delta$).
     Therefore, for all $\delta \ge \delta_2$ sufficiently large, every summand is at most $\exp(-\frac{c_1}{16}pq\rho_0^2 k\delta^2)$, and summing over $k_1, k_2, k_3$ yields $J_{\Gamma, 2b} \le \frac{1}{8} I_{\Gamma,\mathrm{in}}$. Together with $J_{\Gamma, 2a} \le \frac{1}{8} I_{\Gamma,\mathrm{in}}$, this proves (4.13). $\square$

### 4.6 Completion of Theorem 2 and Corollary 2

**Proof of Theorem 2.** Fix $\rho_0, C_0, \delta_2$ as in Lemmas 4.4 and 4.5. For every $\delta \ge \delta_2$ and every integer $m \in [C_0\delta^{5/3}, \delta^2 - C_0\delta^{5/3}]$, combining (4.3), (4.11), and (4.13) gives
$$k_m(\delta) = e^{\delta^3 H(p)}\,\mathrm{Re}\!\left(\frac{1}{(\delta!)^3}\int_{\mathbb{T}^{3\delta}} G_\Gamma\,\frac{dt\,du\,dv}{(2\pi)^{3\delta}}\right) \ge e^{\delta^3 H(p)}\left(\frac{3}{4} - \frac{1}{4}\right) I_{\Gamma,\mathrm{in}} = \frac{1}{2}e^{\delta^3 H(p)} I_{\Gamma,\mathrm{in}} > 0. \qquad \square$$

**Proof of Corollary 2.** Without loss of generality take $C_0 \in \mathbb{N}_{\ge 1}$, and let $m \ge m_2 := \max(\delta_2^2, (7C_0)^6)$ and $\delta_* := \lceil\sqrt{m}\rceil + C_0\lceil m^{1/3}\rceil$. Since $m^{1/6} \ge 7C_0 \ge 7$, we have $C_0 m^{1/3} \le \frac{1}{7}\sqrt{m}$ and $C_0 + 1 \le 2C_0 \le \frac{2}{7^3}\sqrt{m} < \frac{3}{28}\sqrt{m}$, whence
$$\sqrt{m} + C_0 m^{1/3} \le \delta_* \le \frac{5}{4}\sqrt{m}.$$
Consider any integer $\delta \in [\delta_*, 2\delta_* - 1]$. Then $\delta \ge \sqrt{m} \ge \delta_2$ and $\delta < 2\delta_* \le \frac{5}{2}\sqrt{m}$.
1. *Lower window $C_0\delta^{5/3} \le m$:* Since $5^5 = 3125 < 4000 = 2^5 \cdot 5^3$, we have $(5/2)^{5/3} < 5 < 7$, so
   $$C_0\delta^{5/3} < C_0\left(\frac{5}{2}\right)^{5/3} m^{5/6} < 7 C_0 m^{5/6} \le m.$$
2. *Upper window $m \le \delta^2 - C_0\delta^{5/3}$:* At $\delta = \delta_*$, using $5^5 = 3125 < 8192 = 4^5 \cdot 2^3$ (so $(5/4)^{5/3} < 2$),
   $$\delta_*^2 - m \ge (\sqrt{m} + C_0 m^{1/3})^2 - m > 2 C_0 m^{5/6} > C_0\left(\frac{5}{4}\right)^{5/3} m^{5/6} \ge C_0\delta_*^{5/3}.$$
   Moreover, $f(x) := x^2 - C_0 x^{5/3}$ has derivative $f'(x) = x^{2/3}(2 x^{1/3} - \frac{5}{3}C_0) > 0$ for all $x \ge \delta_*$ (as $\delta_*^{1/3} \ge m^{1/6} \ge 7C_0 > \frac{5}{6}C_0$), so $f(\delta) \ge f(\delta_*) > m$ for every $\delta \ge \delta_*$.

By Theorem 2, $k_m(\delta) > 0$ for every integer $\delta \in [\delta_*, 2\delta_* - 1]$. In particular, $k_m(\delta_*) > 0$, proving Part (1): $\lceil\sqrt{m}\rceil \le e'(m) \le \delta_* \le \sqrt{m} + C_0 m^{1/3} + C_0 + 1$.

For Part (2), let $\delta \ge \delta_*$ be any integer. By Euclidean division, $\delta = q'\delta_* + r'$ with $q' \ge 1$ and $0 \le r' < \delta_*$, so
$$\delta = (q' - 1)\delta_* + (\delta_* + r').$$
Both $\delta_*$ and $\delta_* + r' \in [\delta_*, 2\delta_* - 1]$ belong to the additive submonoid $\mathcal{E}'(m)$ (`1511.02927` L2034 / Christandl–Harrow–Mitchison 2007), hence $\delta \in \mathcal{E}'(m)$. $\square$

---

## 5. Summary of Exact Mechanical Verification (`verify.py`)

`verify.py` uses **100% exact arithmetic (`int` and `fractions.Fraction`; zero floats)** and passes all six suites (`PASS`, exit code `0`):
- **Suite 1:** Independently computes the exact Laurent constant-term formula (2.2) for $\delta = 2$ ($m = 0..4$: `[1,1,1,1,1]`) and $\delta = 3$ ($m = 0..9$: `[1,1,0,1,1,1,1,0,1,1]`) and verifies exact agreement with the $S_{m\delta}$ Murnaghan–Nakayama character-sum formula $k_m(\delta) = \frac{1}{(m\delta)!}\sum_\sigma \chi_{m\times\delta}(\sigma)^3$ and mirror symmetry.
- **Suite 2:** Verifies in exact rational arithmetic across seven values of $p \in (0, 1)$ and equal/unequal cluster sizes $(r_1, r_2, r_3)$: pairwise-difference shift identity (4.4), exact cubic imaginary cancellation (4.5), exact 6-term quartic identity (4.6) and negativity bound (4.7), and direct exact differentiation of $\eta_j(t)$ verifying $M(t)_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$, $\mathrm{tr}(M) = 0$, $\|M\|_F^2 \le 2 T_2$, $\|M^2\|_F^2 \le 16 T_4$, and the non-symmetric Jacobian identity $(I + iM)(M + iI) = i(I + M^2)$.
- **Suite 3:** Verifies the explicit $C^2$ cutoff $P(s)$ in (4.1) ($C^2$ gluing at $s=0,1$, monotonicity, $\max P' = \frac{512}{243}$ at $s = \frac{1}{9}$), the exact Bernoulli phase derivative (2.5) via rational tangent parametrization, and the Vandermonde Young-inequality bound (3.2) for $q = 1, 2, 3, 4$.
- **Suite 4:** Exhaustively enumerates all Wick perfect matchings confirming $\mathbb{E}[\mathrm{tr}\,H^2] = \delta^2$, $\mathbb{E}[\mathrm{tr}\,H^4] = 2\delta^3 + \delta$, and $\mathbb{E}[(\mathrm{tr}\,H^3)^2] = 12\delta^3 + 3\delta$, and checks the exact factorial ratio inequalities in Lemma 2.3(3).
- **Suite 5:** Verifies the exact integer inequalities $5^5 < 2^5\cdot 5^3$ and $5^5 < 4^5\cdot 2^3$, the Corollary 1 and Corollary 2 window inequalities for $C_0 \in \{1, 5, 20, 100\}$ across $m \ge (7C_0)^6$, and the Euclidean-division monoid conductor identity.
- **Suite 6:** Runs an AST audit on `verify.py` confirming zero floating-point literals, zero float-math imports, and zero true-division `/` operators.
