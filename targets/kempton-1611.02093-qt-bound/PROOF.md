# Potential–Time Trade-off for Perfect State Transfer (`arXiv:1611.02093v2`)

## Problem Statement

Primary source: Mark Kempton, Gabor Lippner, and Shing-Tung Yau, *Perfect state transfer on graphs with a potential*, `arXiv:1611.02093v2` (`quant-ph`, 2016; *Quantum Inf. Comput.* 17(3–4):303–327, 2017), `quantum_path_final.tex`, lines 81–84, 120–125, and 351–403.

For a finite simple graph $G = (V, E)$ with adjacency matrix $A$ and real diagonal potential $Q = \operatorname{diag}(Q_v)_{v \in V}$, the Hamiltonian is $H = A - Q$ and the evolution matrix is $U(t) = e^{itH}$. Perfect state transfer (PST) between distinct vertices $u, v \in V$ occurs at time $t > 0$ if $|U(t)_{u,v}| = 1$ (equivalently, $U(t) e_u = \gamma e_v$ for some $\gamma \in \mathbb{C}$ with $|\gamma| = 1$). Note that replacing $Q$ by $-Q$ leaves the problem unchanged up to sign of potential; replacing $Q$ by $Q + cI$ leaves $|U(t)_{u,v}|$ and all PST times unchanged.

For $P_3$ with potential magnitude $q$ on the middle vertex ($H = \bigl(\begin{smallmatrix} 0&1&0\\1&q&1\\0&1&0 \end{smallmatrix}\bigr)$), Kempton–Lippner–Yau proved that every nonzero $q$ inducing PST at time $t > 0$ satisfies $q \cdot t \ge 2\pi$, and asked (`quantum_path_final.tex`, L401–403):

> Unless $q = 0$, we see that $q \cdot t \ge 2\pi\sqrt{\ell^2} \ge 2\pi$, in other words, $q$ and $t$ cannot be small at the same time. Small values of the potential require long waiting times before tunneling first occurs. It is an interesting open question if this is a phenomenon for general graphs with potential for which tunneling occurs.

We resolve **both** the quantitative bound ($q \cdot t \ge 2\pi$, or $q \cdot t \ge c$ for any $c > 0$) and the qualitative question ("small potential forces long waiting time") completely and elementarily.

---

## Theorem 1 (Quantitative Bound Fails: $\inf_{q > 0} (q \cdot t) = 0$ on $K_4 - e$)

Let $D = K_4 - e$ be the $4$-vertex diamond graph with vertex set $\{u, v, w_1, w_2\}$ and edge set $\{uw_1, uw_2, vw_1, vw_2, w_1 w_2\}$, so $u$ and $v$ are **non-adjacent** twins sharing common neighborhood $\{w_1, w_2\}$. For $q \in \mathbb{R}$, set
$$Q(q) := \operatorname{diag}(0, 0, q, q), \qquad H(q) := A_D - Q(q) = \begin{pmatrix} 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \\ 1 & 1 & -q & 1 \\ 1 & 1 & 1 & -q \end{pmatrix}.$$

1. **No unperturbed PST:** At $q = 0$, $H(0) = A_D$ does **not** admit PST between $u$ and $v$ at any time $t > 0$.
2. **Exact Pell family with $q_m \cdot t_m \to 0$:** For each integer $m \ge 1$, define positive integers $k_m, \ell_m$ by
   $$k_m + \ell_m\sqrt{17} := (33 + 8\sqrt{17})^m,$$
   so $k_m^2 - 17\ell_m^2 = 1$, $k_m$ is odd, $\ell_m$ is even, and $\gcd(k_m, \ell_m) = 1$. Set
   $$q_m := 1 - \frac{4\ell_m}{\sqrt{16\ell_m^2 + 1}}, \qquad t_m := \frac{\pi}{2}\sqrt{16\ell_m^2 + 1}.$$
   Then for every $m \ge 1$:
   - $q_m \in (0, 1)$, $\|Q(q_m)\|_\infty = q_m$, $Q(q_m)_u = Q(q_m)_v = 0$, $q_m \to 0^+$, and $t_m \to \infty$;
   - $H(q_m)$ admits exact PST from $u$ to $v$ at time $t_m$, with $e^{it_m H(q_m)} e_u = -e_v$;
   - $t_m$ is the **exact minimum** positive PST time of $H(q_m)$ between $u$ and $v$;
   - $$q_m \cdot t_m = \frac{\pi}{2\bigl(\sqrt{16\ell_m^2 + 1} + 4\ell_m\bigr)} < \frac{\pi}{16\ell_m} \xrightarrow{m \to \infty} 0.$$
   In particular, for $m = 1$ ($k_1 = 33, \ell_1 = 8$), $q_1 = 1 - \frac{32}{\sqrt{1025}} \approx 4.879 \times 10^{-4}$, $t_1 = \frac{\pi}{2}\sqrt{1025} \approx 50.290$, and $q_1 t_1 \approx 0.02454 \ll 2\pi$. *(Even simpler: at $q = 1$, $t = \frac{\pi}{2}$ already gives $q \cdot t = \frac{\pi}{2} < 2\pi$.)*

3. **Same conclusion in endpoint-potential and traceless gauges:**
   - Setting $Q'(q) := \operatorname{diag}(q, q, 0, 0)$ (potential supported solely on $\{u, v\}$) and defining $k_m' + \ell_m'\sqrt{17} := (4 + \sqrt{17})^{2m - 1}$ ($m \ge 1$; $(k_m')^2 - 17(\ell_m')^2 = -1$, $k_m'$ even, $\ell_m'$ odd), the values $q_m' := \frac{4\ell_m'}{\sqrt{16(\ell_m')^2 - 1}} - 1 > 0$ and $t_m' := \frac{\pi}{2}\sqrt{16(\ell_m')^2 - 1}$ give exact minimum-time PST with $q_m' t_m' = \frac{\pi}{2(4\ell_m' + \sqrt{16(\ell_m')^2 - 1})} < \frac{\pi}{8\ell_m'} \to 0$ (at $m = 1$: $q_1' = \frac{4}{\sqrt{15}} - 1 \approx 0.03280$, $t_1' = \frac{\pi}{2}\sqrt{15} \approx 6.0837$, $q_1' t_1' \approx 0.1995 \ll 2\pi$).
   - Shifting $Q(q_m)$ by $-\frac{q_m}{2} I_4$ yields a traceless potential $\widetilde{Q}_m = \operatorname{diag}(-\frac{q_m}{2}, -\frac{q_m}{2}, \frac{q_m}{2}, \frac{q_m}{2})$ with $\|\widetilde{Q}_m\|_\infty t_m = \frac{1}{2} q_m t_m \to 0$ (and $\|Q(q_m)\|_1 t_m = 2 q_m t_m \to 0$).

### Proof

Consider the orthonormal basis of $\mathbb{R}^4$:
$$f_1 := \frac{1}{\sqrt{2}}(1, -1, 0, 0)^T, \quad f_2 := \frac{1}{\sqrt{2}}(0, 0, 1, -1)^T, \quad f_3 := \frac{1}{\sqrt{2}}(1, 1, 0, 0)^T, \quad f_4 := \frac{1}{\sqrt{2}}(0, 0, 1, 1)^T.$$
Direct multiplication shows $H(q) f_1 = 0$, $H(q) f_2 = (-1 - q) f_2$, and on $\operatorname{span}\{f_3, f_4\}$, $H(q)$ acts as the real symmetric $2 \times 2$ matrix
$$M(q) := \begin{pmatrix} 0 & 2 \\ 2 & 1 - q \end{pmatrix}.$$
Let $s(q) := (1 - q)^2 + 16 \ge 16$. The eigenvalues of $M(q)$ are
$$\lambda_\pm := \frac{(1 - q) \pm \sqrt{s(q)}}{2},$$
with orthonormal eigenvectors $v_\pm = \alpha_\pm f_3 + \beta_\pm f_4$ satisfying $\alpha_+^2 + \alpha_-^2 = 1$ and $\alpha_\pm \ne 0$ (since the off-diagonal entry $2$ is nonzero, neither $f_3$ nor $f_4$ is an eigenvector of $M(q)$).

Since $e_u = \frac{1}{\sqrt{2}}(f_3 + f_1)$ and $e_v = \frac{1}{\sqrt{2}}(f_3 - f_1)$ are orthogonal to $f_2$, we obtain for every $t \in \mathbb{R}$:
$$e^{itH(q)} e_u = \frac{1}{2}\Bigl(\bigl(\alpha_+^2 e^{it\lambda_+} + \alpha_-^2 e^{it\lambda_-} + 1\bigr) e_u + \bigl(\alpha_+^2 e^{it\lambda_+} + \alpha_-^2 e^{it\lambda_-} - 1\bigr) e_v + \sqrt{2}(\alpha_+\beta_+ e^{it\lambda_+} + \alpha_-\beta_- e^{it\lambda_-}) f_4\Bigr).$$
Since $\alpha_+^2, \alpha_-^2 > 0$ and $\alpha_+^2 + \alpha_-^2 = 1$, the triangle inequality gives
$$\bigl|\alpha_+^2 e^{it\lambda_+} + \alpha_-^2 e^{it\lambda_-} - 1\bigr| \le \alpha_+^2 + \alpha_-^2 + 1 = 2,$$
with equality (i.e., $|U(t)_{u,v}| = 1$, in which case $U(t)_{u,v} = -1$ and all other entries of column $u$ vanish by unitarity) **if and only if**
$$e^{it\lambda_+} = e^{it\lambda_-} = -1.$$

Equivalently, there exist integers $k, r \in \mathbb{Z}$ with $k \ge 1$ (for $t > 0$) such that
$$t(\lambda_+ - \lambda_-) = 2\pi k, \qquad t\lambda_+ = (2r + 1)\pi.$$
Setting $\ell := 2r + 1 - k \in \mathbb{Z}$ (so $\ell$ and $k$ have **opposite parity**), and using $\lambda_+ - \lambda_- = \sqrt{s(q)}$ and $\lambda_+ + \lambda_- = 1 - q$, these two equations are equivalent to:
$$t = \frac{2\pi k}{\sqrt{s(q)}} \qquad \text{and} \qquad \frac{1 - q}{\sqrt{(1 - q)^2 + 16}} = \frac{\ell}{k}. \tag{1}$$
Note that (1) always forces $|\ell| < k$, and squaring the second equation yields
$$(k^2 - \ell^2)(1 - q)^2 = 16\ell^2, \qquad s(q) = \frac{16 k^2}{k^2 - \ell^2}, \qquad t = \frac{\pi}{2}\sqrt{k^2 - \ell^2}. \tag{2}$$

**Proof of (1):** At $q = 0$, the second equation of (1) reads $\frac{1}{\sqrt{17}} = \frac{\ell}{k}$, which has no rational solution since $17$ is not a perfect square. Hence $H(0) = A_D$ admits no PST between $u$ and $v$.

**Proof of (2):** First check the Pell recurrence for $k_m + \ell_m\sqrt{17} = (33 + 8\sqrt{17})^m$. At $m = 1$, $k_1 = 33$ (odd), $\ell_1 = 8$ (even), and $k_1^2 - 17\ell_1^2 = 1089 - 1088 = 1$. Inductively,
$$k_{m+1} = 33 k_m + 136 \ell_m, \qquad \ell_{m+1} = 8 k_m + 33 \ell_m.$$
Taking norms gives $k_{m+1}^2 - 17\ell_{m+1}^2 = (k_m^2 - 17\ell_m^2)(33^2 - 17 \cdot 8^2) = 1$, so in particular $\gcd(k_m, \ell_m) = 1$. Reducing modulo $2$ gives $k_{m+1} \equiv k_m \equiv 1$ and $\ell_{m+1} \equiv \ell_m \equiv 0 \pmod 2$, so $k_m$ and $\ell_m$ have opposite parity for every $m \ge 1$. Moreover $k_m > \ell_m \ge 8 \cdot 33^{m-1} \to \infty$.

Now check $q_m = 1 - \frac{4\ell_m}{\sqrt{16\ell_m^2 + 1}}$ and $t_m = \frac{\pi}{2}\sqrt{16\ell_m^2 + 1}$ satisfy (1) with $(k, \ell) = (k_m, \ell_m)$:
- Clearly $0 < \frac{4\ell_m}{\sqrt{16\ell_m^2 + 1}} < 1$, so $q_m \in (0, 1)$.
- Since $k_m^2 - \ell_m^2 = 16\ell_m^2 + 1$, we have $(1 - q_m)^2 = \frac{16\ell_m^2}{16\ell_m^2 + 1}$ and
  $$s(q_m) = (1 - q_m)^2 + 16 = \frac{16(16\ell_m^2 + 1) + 16\ell_m^2}{16\ell_m^2 + 1} = \frac{16(17\ell_m^2 + 1)}{16\ell_m^2 + 1} = \frac{16 k_m^2}{k_m^2 - \ell_m^2}.$$
- Hence $\frac{1 - q_m}{\sqrt{s(q_m)}} = \frac{4\ell_m / \sqrt{k_m^2 - \ell_m^2}}{4 k_m / \sqrt{k_m^2 - \ell_m^2}} = \frac{\ell_m}{k_m}$, and $\frac{2\pi k_m}{\sqrt{s(q_m)}} = \frac{\pi}{2}\sqrt{k_m^2 - \ell_m^2} = t_m$.

Therefore (1) holds, giving exact PST $e^{it_m H(q_m)} e_u = -e_v$. For minimality of $t_m$, any positive PST time $t > 0$ for $H(q_m)$ must satisfy (1) for some integer pair $(k', \ell')$ with $k' \ge 1$ and $\frac{\ell'}{k'} = \frac{\ell_m}{k_m}$; since $\gcd(k_m, \ell_m) = 1$, we must have $k' \ge k_m$, hence $t = \frac{2\pi k'}{\sqrt{s(q_m)}} \ge t_m$.

Finally, rationalizing the numerator gives
$$q_m \cdot t_m = \frac{\pi}{2}\bigl(\sqrt{16\ell_m^2 + 1} - 4\ell_m\bigr) = \frac{\pi}{2\bigl(\sqrt{16\ell_m^2 + 1} + 4\ell_m\bigr)} < \frac{\pi}{16\ell_m} \xrightarrow{m \to \infty} 0.$$
(And at $q = 1$, $(k, \ell) = (1, 0)$ satisfies (1) with $t = \frac{\pi}{2}$, giving $q \cdot t = \frac{\pi}{2} < 2\pi$.)

**Proof of (3):** Note $A_D - Q'(q) = \bigl(A_D - Q(-q)\bigr) - q I_4$, so $H'(q) = A_D - Q'(q)$ induces PST at time $t > 0$ iff $H(-q)$ does (with $e^{itH'(q)} e_u = -e^{-itq} e_v$), i.e. iff $\frac{1 + q}{\sqrt{(1 + q)^2 + 16}} = \frac{\ell}{k}$ for opposite-parity $k > |\ell|$. Defining $k_m' + \ell_m'\sqrt{17} := (4 + \sqrt{17})^{2m - 1}$ ($m \ge 1$): at $m = 1$, $(k_1', \ell_1') = (4, 1)$ satisfies $4^2 - 17 \cdot 1^2 = -1$ with $k_1'$ even and $\ell_1'$ odd; multiplying by $(4 + \sqrt{17})^2 = 33 + 8\sqrt{17}$ preserves both the norm $-1$ (hence $\gcd(k_m', \ell_m') = 1$) and the parities modulo $2$. Setting $q_m' = \frac{4\ell_m'}{\sqrt{16(\ell_m')^2 - 1}} - 1 > 0$ and $t_m' = \frac{\pi}{2}\sqrt{16(\ell_m')^2 - 1}$ gives $(k_m')^2 - (\ell_m')^2 = 16(\ell_m')^2 - 1$, $s(-q_m') = \frac{16(k_m')^2}{(k_m')^2 - (\ell_m')^2}$, exact minimum-time PST, and
$$q_m' \cdot t_m' = \frac{\pi}{2}\bigl(4\ell_m' - \sqrt{16(\ell_m')^2 - 1}\bigr) = \frac{\pi}{2\bigl(4\ell_m' + \sqrt{16(\ell_m')^2 - 1}\bigr)} < \frac{\pi}{8\ell_m'} \xrightarrow{m \to \infty} 0.$$
Shifting $Q(q_m)$ by $-\frac{q_m}{2} I_4$ preserves all PST times and multiplies $\|\cdot\|_\infty$ by $\frac{1}{2}$. $\square$

---

## Theorem 2 (Sharp Trade-off Exponent on $K_4 - e$)

For every $q > 0$ and every time $t > 0$ at which $H(q) = A_D - \operatorname{diag}(0, 0, q, q)$ admits PST between $u$ and $v$, we have
$$q \cdot t^2 > \frac{\pi^2}{8},$$
and along the Pell sequence of Theorem 1(2),
$$\lim_{m \to \infty} q_m \cdot t_m^2 = \frac{\pi^2}{8}.$$

### Proof

By (1)–(2), there exist integers $k \ge 1$ and $\ell$ of opposite parity with $k > |\ell|$ such that $t = \frac{\pi}{2}\sqrt{k^2 - \ell^2}$ and $(1 - q)^2 = \frac{16\ell^2}{k^2 - \ell^2}$.
- If $q \ge 1$, then $q \cdot t^2 \ge 1 \cdot \frac{\pi^2}{4}(k^2 - \ell^2) \ge \frac{\pi^2}{4} > \frac{\pi^2}{8}$ (as $k > |\ell| \implies k^2 - \ell^2 \ge 1$).
- If $0 < q < 1$, then $\frac{16\ell^2}{k^2 - \ell^2} = (1 - q)^2 < 1$, so $k^2 - 17\ell^2 > 0$. Since $k^2 - 17\ell^2 \in \mathbb{Z}$, we have $k^2 - 17\ell^2 \ge 1$, whence
  $$2q > 2q - q^2 = 1 - (1 - q)^2 = \frac{k^2 - 17\ell^2}{k^2 - \ell^2} \ge \frac{1}{k^2 - \ell^2} = \frac{\pi^2}{4t^2},$$
  giving $q \cdot t^2 > \frac{\pi^2}{8}$.

Along the Pell sequence of Theorem 1(2), $q_m t_m^2 = \frac{\pi^2}{4}\cdot\frac{\sqrt{16\ell_m^2 + 1}}{\sqrt{16\ell_m^2 + 1} + 4\ell_m} \to \frac{\pi^2}{8}$ as $\ell_m \to \infty$. $\square$

*(Remark: The qualitative difference between $P_3$ in `1611.02093` and $K_4 - e$ comes from the unperturbed spectral ratio $\alpha = \frac{\lambda_+ + \lambda_- - 2\mu}{\lambda_+ - \lambda_-}$ at $q = 0$: for $P_3$ it is rational ($\alpha = 0$), forcing $|q| = \Omega(|\ell|/k) \ge \Omega(1/k)$ and hence $q \cdot t \ge 2\pi$; for $K_4 - e$ it is quadratic irrational ($\alpha = 1/\sqrt{17}$), allowing Diophantine approximation $|\alpha - \ell/k| = \Theta(1/k^2)$ and hence $q \cdot t = \Theta(1/t) \to 0$ with sharp $q \cdot t^2 \to \pi^2/8$.)*

---

## Theorem 3 (Qualitative Waiting-Time Property for General Graphs)

Let $G$ be any finite simple graph and $u, v \in V(G)$ be distinct vertices such that $H_0 = A_G$ (i.e., $Q = 0$) does **not** admit PST between $u$ and $v$ at any time $t > 0$. Then for every $T > 0$, there exists $\delta = \delta(G, u, v, T) > 0$ such that for every real diagonal matrix $Q$ with $\|Q\|_\infty \le \delta$ and every time $t > 0$, if $H = A_G - Q$ admits PST between $u$ and $v$ at time $t$, then $t > T$.

### Proof

Suppose for contradiction that for some $T > 0$, there exist sequences of real diagonal matrices $Q^{(r)}$ with $\|Q^{(r)}\|_\infty \to 0$ and times $t_r \in (0, T]$ such that $\bigl|(e^{it_r(A_G - Q^{(r)})})_{u,v}\bigr| = 1$ for all $r$. Since $[0, T]$ is compact, passing to a subsequence we may assume $t_r \to t^* \in [0, T]$. By continuity of the matrix exponential,
$$\bigl|(e^{it^* A_G})_{u,v}\bigr| = \lim_{r \to \infty} \bigl|(e^{it_r(A_G - Q^{(r)})})_{u,v}\bigr| = 1.$$
Since $u \ne v$, we have $(e^{i \cdot 0 \cdot A_G})_{u,v} = \delta_{u,v} = 0$, so $t^* > 0$. Thus $A_G$ admits PST between $u$ and $v$ at time $t^* > 0$, contradicting the hypothesis. $\square$

*(Remark: The hypothesis that $A_G$ lacks PST is necessary, since if $A_G$ already has PST at time $t_0 > 0$, then the nonzero constant potential $Q = \varepsilon I$ with $\varepsilon \to 0^+$ yields PST at the same fixed time $t_0$ with $\|Q\|_\infty \cdot t_0 = \varepsilon t_0 \to 0$.)*

---

## Exact Verification

`verify.py` (pure Python stdlib using `int`, `Fraction`, and 80-digit `decimal.Decimal` — zero IEEE-754 floating point) checks:
- The Pell sequences $(k_m, \ell_m)$ for $m = 1, \dots, 6$ and $(k_m', \ell_m')$ for $m = 1, \dots, 6$ (norms $\pm 1$, opposite parity, coprimality, exact algebraic identities (1)–(2));
- Full $4 \times 4$ matrix spectral decomposition and $e^{it_m H(q_m)} e_u = -e_v$ (and $e^{it_m' H'(q_m')} e_u = -e^{-it_m' q_m'} e_v$) to 60+ decimal digits for $m = 1, \dots, 5$, plus the $q = 1, t = \pi/2$ case;
- $q_m t_m < \pi / (16\ell_m)$ and $q_m t_m^2 > \pi^2/8$ approaching $\pi^2/8$ (and $q_m' t_m' < \pi / (8\ell_m')$);
- Exact matrix identity $A_D - Q'(q) = (A_D - Q(-q)) - q I_4$ and exact action of $H(q)$ on $\{f_1, f_2, f_3, f_4\}$;
- Minimality check over $1 \le k' < k_1 = 33$ for $q_1$ (and $1 \le k' < k_2' = 268$ for $q_2'$) and Theorem 2 over all 2364 valid $(k, \ell)$ pairs with $k < 200$;

printing `PASS`.
