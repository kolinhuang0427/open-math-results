# Counterexample to `communication-krw-kparty-slice-removal-r2` (Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal for Cylinder Intersections)

- **Target:** [`TARGET.md`](TARGET.md) (`communication-krw-kparty-slice-removal-r2`, primary source `watch/snapshots/open-conjectures/conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md`, commit `be016912`, updated `2026-12-06T15:51:00Z`)
- **Author:** `attack-1` (`2026-12-13T01:02Z` – `01:20Z` UTC)
- **Label:** **Disproof / explicit counterexample with analytic dual witness and exact zero-float mechanical verification (`verify.py`)**
- **Verification Command:** `python3 -W error targets/communication-krw-kparty-slice-removal-r2/verify.py` (`ALL 5/5 EXACT ZERO-FLOAT SUITES: PASS`, pure stdlib `int`/`fractions.Fraction`, `AST(0,0,0)` zero floats or external libraries)

---

## 1. Exact Target Statement (Verbatim from `CONJECTURE.md`)

Let $k \ge 3$ be an integer and let $X_1, \dots, X_k$ be finite nonempty sets with product $\Omega = X_1 \times \dots \times X_k$ endowed with the uniform probability measure $\mathbb{E}_\Omega[g] = \frac{1}{|\Omega|} \sum_{x \in \Omega} g(x)$. Write $x_{-i} \in \Omega_{-i} := \prod_{j \neq i} X_j$.

- A **$k$-cylinder intersection** is a subset $F \subseteq \Omega$ whose indicator factorizes as $F(x) = \prod_{i=1}^k C_i(x_{-i})$ for Boolean functions $C_i : \Omega_{-i} \to \{0, 1\}$.
- A **$k$-slice** is a subset $S \subseteq \Omega$ of the form $S(x) = A(x_i) \cdot B(x_{-i})$ for some $i \in [k]$ and Boolean functions $A : X_i \to \{0, 1\}$, $B : \Omega_{-i} \to \{0, 1\}$. Let $\mathcal{S}_k(\Omega; \tau) := \{S \in \mathcal{S}_k(\Omega) : \mathbb{E}_\Omega[S] \ge \tau\}$.
- The **fractional $k$-slice cover number** $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ satisfies (by LP duality):
  $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) \;=\; \max \left\{ \sum_{x \in F} p(x) \;\middle|\; p : F \to \mathbb{R}_{\ge 0},\; \forall S \in \mathcal{S}_k(\Omega; \tau):\; \sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S] \right\}.$$

> **Conjecture (`communication-krw-kparty-slice-removal-r2`).**
> For every integer $k \ge 3$, every tuple of finite nonempty sets $(X_1, \dots, X_k)$ with $\Omega = X_1 \times \dots \times X_k$, and every $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu = \mathbb{E}_\Omega[F] > 0$,
> $$\Big(\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)\Big)^{\binom{k}{2} + 1} \;\le\; \mu.$$

We **disprove** this conjecture at $k = 4$ ($\binom{4}{2} + 1 = 7$) by constructing an explicit finite $4$-cylinder intersection $F \subseteq (\mathbb{F}_q^{10})^4$ and an explicit constant nonnegative dual witness $p : F \to \mathbb{R}_{\ge 0}$ that is feasible for every $S \in \mathcal{S}_4(\Omega; \mu)$ and violates $(\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu))^7 \le \mu$ by a factor exceeding **$1{,}496$**. Moreover, the same construction refutes **every** polynomial-exponent bound $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \le \mu^{1/C}$ for every constant $C > 0$, showing $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \ge e^{-c_0\sqrt{\log(1/\mu)}}$ is achievable at $k = 4$.

---

## 2. Explicit Counterexample Construction ($k = 4$)

### 2.1 Explicit Lucas-Certified Prime $q$ and Behrend Sphere $B \subset \mathbb{F}_q \setminus \{0\}$

Fix the explicit integers:
$$d := 43, \qquad r := 28, \qquad L := 3 d - 2 = 127, \qquad q := 72 \cdot 127^{28} + 1, \qquad m := 5.$$
- **Primality of $q$ (Full Lucas Primality Certificate, verified in `verify.py` Suite 1):** $127$ is prime, $q - 1 = 72 \cdot 127^{28} = 2^3 \cdot 3^2 \cdot 127^{28}$ is completely factored into primes $\{2, 3, 127\}$, and the explicit base $a = 7$ satisfies:
  $$7^{q - 1} \equiv 1 \pmod q, \qquad 7^{(q - 1)/p} \not\equiv 1 \pmod q \quad \text{for every } p \in \{2, 3, 127\}.$$
  By Lucas's Primality Theorem, the multiplicative order of $7$ modulo $q$ equals $q - 1$, so $|\mathbb{Z}_q^\times| = q - 1$ and **$q$ is prime** (61 decimal digits).
- **Behrend Sphere $B$:** For each $R \in \{0, 1, \dots, r(d - 1)^2\} = \{0, 1, \dots, 49392\}$, define the base-$127$ integer sphere
  $$B_R \;:=\; \left\{\, 1 + \sum_{j = 0}^{27} a_j \cdot 127^j \;\middle|\; a = (a_0, \dots, a_{27}) \in \{0, 1, \dots, 42\}^{28},\;\; \sum_{j = 0}^{27} a_j^2 = R \,\right\} \subset \mathbb{Z}.$$
  Because the base-$127$ map $a \mapsto 1 + \sum_{j=0}^{27} a_j 127^j$ is injective on $\{0..42\}^{28}$ and $\{0..42\}^{28}$ is partitioned into the $r(d-1)^2 + 1 = 49393$ sets $B_R$, by the pigeonhole principle there exists $R^* \in \{0, \dots, 49392\}$ such that $B := B_{R^*}$ satisfies
  $$|B| \;\ge\; B_{\mathrm{lb}} \;:=\; \left\lceil \frac{43^{28}}{49393} \right\rceil \;=\; 110522665759744124364654850576153615929508.$$
  Every $x \in B$ lies in the interval $\left[1,\; 1 + 42\cdot\frac{127^{28}-1}{126}\right] = \left[1,\; \frac{127^{28} + 2}{3}\right] \subset \{1, \dots, q - 1\}$. In particular, identifying $B$ with its image in $\mathbb{F}_q = \mathbb{Z}/q\mathbb{Z}$, we have **$0 \notin B$**, and since $q > 3 \cdot 127^{28}$ is prime, the four sets
  $$I_1 := B, \qquad I_2 := -B, \qquad I_3 := B, \qquad I_4 := 3 B$$
  all lie in $\mathbb{F}_q \setminus \{0\}$ and each have exact cardinality $|I_1| = |I_2| = |I_3| = |I_4| = |B|$.

### 2.2 Symplectic $2$-Cocycle $4$-Cylinder Intersection $F \subseteq (\mathbb{F}_q^{10})^4$

Set $X_1 = X_2 = X_3 = X_4 := \mathbb{F}_q^{2m} = \mathbb{F}_q^{10}$ (finite nonempty sets of size $q^{10}$), and equip $\mathbb{F}_q^{10}$ with the standard non-degenerate alternating (symplectic) bilinear form
$$\omega(x, y) \;:=\; \sum_{b = 1}^{5} \bigl(x_{2b - 1} y_{2b} - x_{2b} y_{2b - 1}\bigr) \in \mathbb{F}_q \qquad \bigl(\omega(y, x) = -\omega(x, y),\; \omega(x, x) = 0\bigr).$$
Define the four face $2$-cocycles $f_i : \Omega_{-i} \to \mathbb{F}_q$ ($i = 1, 2, 3, 4$) by
$$\begin{aligned}
f_1(x_2, x_3, x_4) &\;:=\; \omega(x_2, x_3) + \omega(x_3, x_4) + \omega(x_4, x_2), \\
f_2(x_1, x_3, x_4) &\;:=\; \omega(x_1, x_3) + \omega(x_3, x_4) + \omega(x_4, x_1), \\
f_3(x_1, x_2, x_4) &\;:=\; \omega(x_1, x_2) + \omega(x_2, x_4) + \omega(x_4, x_1), \\
f_4(x_1, x_2, x_3) &\;:=\; \omega(x_1, x_2) + \omega(x_2, x_3) + \omega(x_3, x_1).
\end{aligned}$$
By skew-symmetry of $\omega$ (the simplicial coboundary identity $\partial^2 = 0$ on the tetrahedron $\Delta^3$),
$$f_1(x_2, x_3, x_4) - f_2(x_1, x_3, x_4) + f_3(x_1, x_2, x_4) - f_4(x_1, x_2, x_3) \;\equiv\; 0 \pmod q \qquad \forall\, (x_1, x_2, x_3, x_4) \in \Omega.$$
Define the four $4$-cylinders $C_i(x_{-i}) := \mathbf{1}[f_i(x_{-i}) \in I_i]$ ($i = 1, 2, 3, 4$) and the **$4$-cylinder intersection**
$$F(x_1, x_2, x_3, x_4) \;:=\; \prod_{i = 1}^{4} C_i(x_{-i}) \;=\; \prod_{i = 1}^{4} \mathbf{1}\bigl[f_i(x_{-i}) \in I_i\bigr] \;\subseteq\; \Omega = (\mathbb{F}_q^{10})^4.$$

---

## 3. Complete Self-Contained Proof of Refutation

### Lemma 1 (Behrend Solution Uniqueness & Exact Regular Marginals)
*The solution set $\mathcal{Q} := \{(a_1, a_2, a_3, a_4) \in I_1 \times I_2 \times I_3 \times I_4 : a_1 - a_2 + a_3 - a_4 \equiv 0 \pmod q\}$ equals $\{(b, -b, b, 3b) : b \in B\}$. In particular, $|\mathcal{Q}| = |B|$, and for every $i \in \{1, 2, 3, 4\}$ and every $a \in I_i$,*
$$g_i(a) \;:=\; \frac{1}{q^2}\,\#\bigl\{(a_1, a_2, a_3, a_4) \in \mathcal{Q} : a_i = a\bigr\} \;=\; \frac{1}{q^2}.$$

*Proof.* Write $(a_1, a_2, a_3, a_4) = (x_1, -x_2, x_3, 3 x_4)$ with $x_1, x_2, x_3, x_4 \in B$. Then $a_1 - a_2 + a_3 - a_4 \equiv 0 \pmod q$ becomes $x_1 + x_2 + x_3 \equiv 3 x_4 \pmod q$. Since every $x \in B$ satisfies $1 \le x \le \frac{127^{28} + 2}{3}$, both $x_1 + x_2 + x_3$ and $3 x_4$ lie in $[3,\; 127^{28} + 2] \subset [1, q - 1]$, so the congruence holds iff $x_1 + x_2 + x_3 = 3 x_4$ in $\mathbb{Z}$. Subtracting $3$ and writing $x_\ell - 1 = \sum_{j=0}^{27} a_{\ell, j} 127^j$ ($a_{\ell, j} \in \{0..42\}$), we have $0 \le a_{1,j} + a_{2,j} + a_{3,j} \le 126 < 127$ and $0 \le 3 a_{4, j} \le 126 < 127$, so there are zero base-$127$ carries and hence $a_{1,j} + a_{2,j} + a_{3,j} = 3 a_{4,j}$ for every $j \in \{0..27\}$. By Cauchy–Schwarz,
$$9 R^* \;=\; \sum_{j = 0}^{27} (3 a_{4, j})^2 \;=\; \sum_{j = 0}^{27} (a_{1, j} + a_{2, j} + a_{3, j})^2 \;\le\; 3 \sum_{j = 0}^{27} \bigl(a_{1, j}^2 + a_{2, j}^2 + a_{3, j}^2\bigr) \;=\; 9 R^*,$$
with equality iff $a_{1, j} = a_{2, j} = a_{3, j}$ for every $j$, forcing $a_{4, j} = a_{1, j}$ for every $j$, i.e., $x_1 = x_2 = x_3 = x_4 \in B$. Hence every $a \in I_i$ appears in exactly one quadruple in $\mathcal{Q}$, giving $g_i(a) = 1/q^2$. $\square$

---

### Lemma 2 (Exact Density of $F$)
*The exact uniform density $\mu := \mathbb{E}_\Omega[F]$ of $F$ in $\Omega = (\mathbb{F}_q^{10})^4$ is*
$$\mu \;=\; \frac{q^{10} - 1}{q^{10}} \cdot \frac{|B|}{q^3} \;>\; 0.$$

*Proof.* Fix $(x_2, x_3, x_4) \in (\mathbb{F}_q^{10})^3$ and set $u := x_3 - x_4$, $v := x_2 - x_4$. By skew-symmetry, $f_1(x_2, x_3, x_4) = \omega(x_2 - x_4, x_3 - x_4) = \omega(v, u)$. If $f_1(x_2, x_3, x_4) = a_1 \in I_1$, then since $0 \notin I_1$ we have $\omega(v, u) \neq 0$, which implies $u$ and $v$ are linearly independent over $\mathbb{F}_q$. Because $\omega$ is non-degenerate, the linear map $x_1 \mapsto (\omega(x_1, u), \omega(x_1, v))$ from $\mathbb{F}_q^{10}$ onto $\mathbb{F}_q^2$ is surjective, so as $x_1$ ranges uniformly over $\mathbb{F}_q^{10}$ the pair $(f_2, f_3) = (\omega(x_1, u) + \omega(x_3, x_4),\; \omega(x_1, v) + \omega(x_2, x_4))$ is uniform on $\mathbb{F}_q^2$, while $f_4 = f_1 - f_2 + f_3$ is determined. By Lemma 1, $\mathbb{E}_{x_1}[F(x_1, x_2, x_3, x_4)] = g_1(a_1) = 1/q^2$. Finally, as $(u, v, x_4)$ ranges uniformly over $(\mathbb{F}_q^{10})^3$, if $u = 0$ (prob $q^{-10}$) then $\omega(v, u) = 0 \notin I_1$, while for every $u \neq 0$ (prob $1 - q^{-10}$) the nonzero linear functional $v \mapsto \omega(v, u)$ is uniform on $\mathbb{F}_q$, hitting $I_1$ with probability $|B|/q$. Multiplying gives $\mu = (1 - q^{-10})(|B|/q)(1/q^2) = \frac{q^{10} - 1}{q^{10}} \cdot \frac{|B|}{q^3}$. $\square$

---

### Lemma 3 (Universal Fourier Bound for Every Admissible $4$-Slice)
*For every coordinate $i \in \{1, 2, 3, 4\}$ and every $4$-slice $S(x) = A(x_i) \cdot B(x_{-i}) \in \mathcal{S}_4(\Omega)$ with densities $\alpha := \mathbb{E}_{X_i}[A]$ and $\beta := \mathbb{E}_{\Omega_{-i}}[B]$ ($\mathbb{E}_\Omega[S] = \alpha\beta$),*
$$\mathbb{E}_\Omega\bigl[F \cdot S\bigr] \;\le\; \frac{\alpha\beta}{q^2} \;+\; \frac{|B|^{3/2} \sqrt{\alpha\beta}}{q^5}.$$
*In particular, for every admissible $4$-slice $S \in \mathcal{S}_4(\Omega; \mu)$ ($\alpha\beta \ge \mu$),*
$$\mathbb{E}_\Omega\bigl[F \cdot S\bigr] \;\le\; \frac{101}{100\, q^2}\,\mathbb{E}_\Omega[S].$$

*Proof.* Let $\psi(z) := e^{2\pi\sqrt{-1}\, z / q}$ for $z \in \mathbb{F}_q$. For each $I \subseteq \mathbb{F}_q$, define $\widehat{I}(r) := \frac{1}{q}\sum_{a \in I} \psi(-r a)$ ($r \in \mathbb{F}_q$), so $\mathbf{1}_I(z) = \sum_{r \in \mathbb{F}_q} \widehat{I}(r)\psi(r z)$ and by Parseval and Cauchy–Schwarz,
$$\sum_{r \in \mathbb{F}_q} |\widehat{I}(r)| \;\le\; \sqrt{q \sum_{r \in \mathbb{F}_q} |\widehat{I}(r)|^2} \;=\; \sqrt{q \cdot \frac{|I|}{q}} \;=\; \sqrt{|I|}.$$
Similarly, for $A \subseteq \mathbb{F}_q^{10}$, define $\widehat{A}(\xi) := \mathbb{E}_{x \in \mathbb{F}_q^{10}}[\mathbf{1}_A(x)\psi(\omega(x, \xi))]$ ($\xi \in \mathbb{F}_q^{10}$). Because $\omega$ is non-degenerate, $\xi \mapsto \psi(\omega(\cdot, \xi))$ enumerates all $q^{10}$ characters of $\mathbb{F}_q^{10}$, so Parseval gives $\sum_{\xi \in \mathbb{F}_q^{10}} |\widehat{A}(\xi)|^2 = \alpha$ and $\widehat{A}(0) = \alpha$.

Fix any coordinate $i \in \{1, 2, 3, 4\}$ and write $\{j_1, j_2, j_3\} = \{1, 2, 3, 4\} \setminus \{i\}$. Expanding $\prod_{\ell=1}^3 \mathbf{1}_{I_{j_\ell}}(f_{j_\ell})$ in the $\mathbb{F}_q$-Fourier basis gives
$$\mathbb{E}_\Omega[F \cdot S] \;=\; \sum_{r_1, r_2, r_3 \in \mathbb{F}_q} \widehat{I_{j_1}}(r_1)\widehat{I_{j_2}}(r_2)\widehat{I_{j_3}}(r_3)\, \mathbb{E}_{x_{-i}}\!\left[B(x_{-i})\mathbf{1}_{I_i}(f_i(x_{-i}))\,\mathbb{E}_{x_i}\!\Bigl[A(x_i)\,\psi\bigl(r_1 f_{j_1} + r_2 f_{j_2} + r_3 f_{j_3}\bigr)\Bigr]\right].$$
Collecting the $x_i$-dependent terms in $r_1 f_{j_1} + r_2 f_{j_2} + r_3 f_{j_3} = \omega(x_i, \xi_i(x_{-i})) + \phi_i(x_{-i})$ explicitly for each of the four coordinates yields:
- **$i = 1$** ($j_1, j_2, j_3 = 2, 3, 4$; $u = x_3 - x_4$, $v = x_2 - x_4$): $\xi_1 = (r_1 - r_3) u + (r_2 + r_3) v$, vanishing identically iff $(r_1, r_2, r_3) = (r, -r, r)$, in which case $r(f_2 - f_3 + f_4) = r f_1$.
- **$i = 2$** ($j_1, j_2, j_3 = 1, 3, 4$; $u = x_3 - x_1$, $v = x_4 - x_1$): $\xi_2 = (r_1 + r_3) u - (r_1 - r_2) v$, vanishing identically iff $(r_1, r_2, r_3) = (r, r, -r)$, in which case $r(f_1 + f_3 - f_4) = r f_2$.
- **$i = 3$** ($j_1, j_2, j_3 = 1, 2, 4$; $u = x_4 - x_2$, $v = x_1 - x_2$): $\xi_3 = (r_1 + r_2) u - (r_2 - r_3) v$, vanishing identically iff $(r_1, r_2, r_3) = (-r, r, r)$, in which case $r(-f_1 + f_2 + f_4) = r f_3$.
- **$i = 4$** ($j_1, j_2, j_3 = 1, 2, 3$; $u = x_2 - x_3$, $v = x_1 - x_3$): $\xi_4 = (r_1 - r_3) u + (r_2 + r_3) v$, vanishing identically iff $(r_1, r_2, r_3) = (r, -r, r)$, in which case $r(f_1 - f_2 + f_3) = r f_4$.

In all four cases:
1. **Zero-frequency locus ($\xi_i \equiv 0$, $q$ triples parameterized by $r \in \mathbb{F}_q$):** Here $\mathbb{E}_{x_i}[A(x_i)\psi(0)] = \alpha$, and summing over $r \in \mathbb{F}_q$ evaluates pointwise by Fourier inversion and Lemma 1 to
   $$\alpha\,\mathbb{E}_{x_{-i}}\Bigl[B(x_{-i})\mathbf{1}_{I_i}\bigl(f_i(x_{-i})\bigr)\, g_i\bigl(f_i(x_{-i})\bigr)\Bigr] \;=\; \frac{\alpha}{q^2}\,\mathbb{E}_{x_{-i}}\bigl[B(x_{-i})\mathbf{1}_{I_i}(f_i)\bigr] \;\le\; \frac{\alpha\beta}{q^2}.$$
2. **Non-zero-frequency locus ($\xi_i = c_1 u + c_2 v$ with $(c_1, c_2) \neq (0, 0)$ in $\mathbb{F}_q^2$):** Because $q$ is prime and $(u, v)$ is a bijective reparameterization of two of the three independent uniform coordinates of $x_{-i}$, the vector $\xi_i = c_1 u + c_2 v$ is **exactly uniform** on $\mathbb{F}_q^{10}$ as $x_{-i}$ ranges uniformly over $\Omega_{-i}$. Hence by Cauchy–Schwarz and Parseval,
   $$\left|\mathbb{E}_{x_{-i}}\Bigl[B(x_{-i})\mathbf{1}_{I_i}(f_i)\,\widehat{A}(\xi_i)\,\psi(\phi_i)\Bigr]\right| \;\le\; \sqrt{\mathbb{E}_{x_{-i}}[B^2]}\cdot\sqrt{\mathbb{E}_{x_{-i}}\bigl[|\widehat{A}(\xi_i)|^2\bigr]} \;=\; \sqrt{\beta}\cdot\sqrt{\frac{\alpha}{q^{10}}} \;=\; \frac{\sqrt{\alpha\beta}}{q^5}.$$
   Summing the coefficient moduli over all non-zero-frequency triples gives at most $\prod_{\ell=1}^3 \sum_{r_\ell} |\widehat{I_{j_\ell}}(r_\ell)| \le |B|^{3/2}$, proving $\mathbb{E}_\Omega[F \cdot S] \le \frac{\alpha\beta}{q^2} + \frac{|B|^{3/2}\sqrt{\alpha\beta}}{q^5}$.

Finally, whenever $\alpha\beta \ge \mu = \frac{q^{10} - 1}{q^{10}}\frac{|B|}{q^3}$ (Lemma 2), we have $|B| < q$ and $10000\, q^9 \le q^{10} - 1$ (since $q > 10^{60} > 10001$), so
$$\frac{|B|^{3/2}}{\sqrt{\alpha\beta}\, q^5} \;\le\; \frac{|B|^{3/2}}{\sqrt{\mu}\, q^5} \;=\; \frac{|B|\, q^{3/2}}{\sqrt{q^{10} - 1}} \;<\; \frac{q^{5/2}}{\sqrt{q^{10} - 1}} \;\le\; \frac{1}{100\, q^2},$$
where the final inequality squares to $10000\, q^9 \le q^{10} - 1$. Thus $\mathbb{E}_\Omega[F \cdot S] \le \frac{101}{100\, q^2}\,\mathbb{E}_\Omega[S]$. $\square$

---

### Theorem (Unconditional Refutation of Conjecture `communication-krw-kparty-slice-removal-r2`)
*For the explicit $4$-cylinder intersection $F \subseteq (\mathbb{F}_q^{10})^4$ defined in Section 2 ($q = 72 \cdot 127^{28} + 1$),*
$$\Big(\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu)\Big)^7 \;>\; 1496 \cdot \mu \;>\; \mu.$$

*Proof.* Define the constant nonnegative dual witness $p : F \to \mathbb{R}_{\ge 0}$ by
$$p(x) \;:=\; \frac{100\, q^2}{101\, |\Omega|} \qquad (\forall\, x \in F).$$
By Lemma 3, for every admissible $4$-slice $S \in \mathcal{S}_4(\Omega; \mu)$,
$$\sum_{x \in F} p(x) S(x) \;=\; \frac{100\, q^2}{101}\,\mathbb{E}_\Omega[F \cdot S] \;\le\; \mathbb{E}_\Omega[S],$$
so $p$ is dual-feasible. Hence by LP duality (indeed, weak duality alone),
$$\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \;\ge\; \sum_{x \in F} p(x) \;=\; \frac{100\, q^2}{101}\,\mu \;=\; \frac{100}{101}\,\frac{q^{10} - 1}{q^{10}}\,\frac{|B|}{q}.$$
Therefore $(\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu))^7 > 1496\cdot \mu$ holds whenever $\left(\frac{100 q^2}{101}\right)^7 \mu^6 > 1496$, which upon substituting Lemma 2 and $|B| \ge B_{\mathrm{lb}}$ is equivalent to the exact pure-integer inequality
$$100^7 \cdot (q^{10} - 1)^6 \cdot B_{\mathrm{lb}}^6 \;>\; 1496 \cdot 101^7 \cdot q^{64},$$
verified directly in exact integer arithmetic by `verify.py` (`Suite 2`: exact quotient `= 1496`, strictly exceeding `1`). $\blacksquare$

---

## 4. Corollary: Refutation of ALL Polynomial Exponents $C > 0$ at $k = 4$ (and Why $k = 3$ Escapes)

1. **No Polynomial-Exponent Bound Exists at $k = 4$:** For any constant $C > 0$, choosing $d > 3^{C - 1}$ in the Behrend construction ($L = 3 d - 2$, prime $q \in (3 L^r, 6 L^r)$ by Bertrand's postulate, and $m = 5$) yields $|B| \ge d^r / (r(d-1)^2 + 1) \gg q^{(C-3)/(C-1)}$ as $r \to \infty$, hence $\left(\frac{|B|}{q}\right)^C \gg \frac{|B|}{q^3} \approx \mu$ and $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) > \mu^{1/C}$. Optimizing $d \approx e^{\sqrt{\log q}}$ gives $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \ge e^{-c_0\sqrt{\log(1/\mu)}}$, matching Kelley–Lyu's $k = 3$ subexponential rate as an unconditional **lower bound** at $k = 4$ (`verify.py` Suite 4 checks $C \in \{7, 10, 20, 50\}$ explicitly in exact integer arithmetic).
2. **Why $k = 3$ Escapes (Structural Sanity Check):** At $k = 3$, a $3$-cylinder $C_i(x_{-i})$ sees only two coordinates, so the simplicial $1$-coboundary $f_1(x_2, x_3) = \phi(x_2) - \phi(x_3)$ is additive rather than bilinear: the $x_1$-phase $(r_2 + r_3)\phi(x_1)$ has a *constant* frequency independent of $(x_2, x_3)$, allowing a single $3$-slice $A(x_1) = \{\phi(x_1) \in J\}$ to correlate coherently with all nonzero Fourier modes. At $k = 4$, each $4$-cylinder sees three coordinates, enabling the bilinear symplectic $2$-cocycle $\omega(x_1, c_1 u + c_2 v)$ whose frequency varies uniformly over $\mathbb{F}_q^{2m}$ and annihilates every non-trivial $4$-slice $A(x_i) \times B(x_{-i})$.
