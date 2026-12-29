# Counterexample & Dichotomy Proof — Strong Recurrence of Interval Exchange Words

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Nature of `verify.py`:** The companion script `verify.py` is a **finite-analogue / sanity check only** (verifying the singular Fibonacci Sturmian prefix, exact algebraic/grid identities for a $3$-IET, finite cylinder Cauchy–Schwarz sums, and a finite illustrative orbit). It does **not** prove the almost-everywhere measure-theoretic interval exchange theorem; the full disproof below is an analytic proof combining published ergodic-theory theorems (Avila–Forni 2007, Theorem A; Katok–Stepin 1967; Keane 1975) with Poincaré recurrence, Cauchy–Schwarz, and Fubini's theorem.

- **Target:** Pavel V. Salimov, *"On uniform recurrence of a direct product"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:4** (2010), pp. 1–8 (`doi:10.46298/dmtcs.522`, `hal-00990432v1`, `Zbl 1286.68377`), Section 5 (*Conclusion*), pp. 7–8.
- **Verbatim open problem (§5, pp. 7–8):**
  > *"The problem of uniform recurrence of a direct product is still far from a solution. We prove strong recurrence for the very particular classical case of infinite words. The same is true and will be done in subsequent papers for another classical constructions like Sturmian words (and some of its generalizations) and words constructed from strongly recurrent words by “Toeplitzation” method (including the Toeplitz words themselves). The problem is still open for interval exchange words that are another generalization in some sense of Sturmian words."*

## Answer: **NO** (Complete Dichotomy — Disproved for Non-Rotation $d$-IETs, $d \ge 3$)

1. **Non-rotation irreducible $d$-IET words ($d \ge 3$, including canonical $3$-IETs with $\pi = (3, 2, 1)$):** **FALSE.** For Lebesgue-almost every length vector $\lambda \in \Delta_{d-1}$, Lebesgue-almost every two-sided non-singular orbit coding $x = \omega(z)$ is **not** strongly recurrent (indeed $x \otimes \omega(z')$ fails uniform recurrence for Lebesgue-almost every $z' \in [0, 1)$) — even under the weakened tail / "infinitely-often" definition of uniform recurrence and even under every non-constant letter-to-letter projection $\phi : \{1, \dots, d\} \to \Sigma$ (including binary interval exchange words). This is a short application of Avila–Forni (2007, Theorem A; with Katok–Stepin 1967 for $d = 3$) and Keane (1975) together with ergodicity of $T \times T$, Poincaré recurrence, Cauchy–Schwarz, and Fubini's theorem.
2. **Rotation-type $d$-IET / Sturmian words ($d = 2$, background credited to prior literature):**
   - For unidimensional rotation ($d = 2$) words, **Charlier, Puzynina, and Vandomme** (*Discrete Math.* 2020, `arXiv:1907.00192`, Lemma 24 & Remark 26, citing **Furstenberg 1981**, Prop. 5.4, 5.5, Thm. 5.9, Lem. 5.10, where distal points are called *strongly recurrent*) already established that direct products of same-orientation rotation words are uniformly recurrent, whereas mixing upper and lower orientations can fail uniform recurrence when an intersection is a single point (matching the singular Fibonacci Sturmian pair $x = 10f'$, $y = 01f'$ below).
   - Thus the original contribution here is scoped strictly to the **non-rotation irreducible $d \ge 3$ IET disproof** (Theorem 1). For completeness, Section 2 reproduces the short self-contained proof (Ellis–Numakura idempotent lemma) that every non-singular irrational-rotation coding is strongly recurrent, alongside the explicit singular Fibonacci pair illustrating the literal endpoint failure.

---

## 1. Theorem 1 (Disproof for Non-Rotation Irreducible $d$-IETs, $d \ge 3$)

Let $d \ge 3$ and let $\pi$ be any irreducible permutation of $\{1, \dots, d\}$ that is not a rotation (i.e., $\pi(i+1) - \pi(i) \not\equiv 1 \pmod d$ for some $i$; for $d = 3$, the canonical example is $\pi = (3, 2, 1)$). Let $\Delta_{d-1} = \{\lambda \in \mathbb{R}_{>0}^d : \sum_{i=1}^d \lambda_i = 1\}$, partition $[0, 1)$ into half-open intervals $I_i = [\beta_{i-1}, \beta_i)$ ($\beta_0 = 0$, $\beta_i = \sum_{j=1}^i \lambda_j$), let $T = T_{\lambda, \pi} : [0, 1) \to [0, 1)$ be the right-continuous interval exchange transformation translating each $I_i$ to its $\pi$-reordered position, and let $\omega(z) \in \{1, \dots, d\}^{\mathbb{N}_0}$ be its coding $\omega(z)_n = j \iff T^n(z) \in I_j$ ($n \ge 0$).

Then for **Lebesgue-almost every** $\lambda \in \Delta_{d-1}$:
1. Every word $\omega(z)$ ($z \in [0, 1)$) is uniformly recurrent (hence so is $\phi(\omega(z))$ for every letter-to-letter map $\phi : \{1, \dots, d\} \to \Sigma$).
2. Letting $S_{\mathrm{orb}} = \bigcup_{k \in \mathbb{Z}} T^k(\{\beta_0, \beta_1, \dots, \beta_{d-1}\})$ (countable, Lebesgue measure $0$), for **$(m \times m)$-almost every** pair $(z, z') \in ([0, 1) \setminus S_{\mathrm{orb}})^2$ (where $m$ is Lebesgue measure on $[0, 1)$):
   - every symbol pair $\langle a, b \rangle \in \{1, \dots, d\}^2$ occurs **infinitely often** in $\omega(z) \otimes \omega(z')$, and
   - for every $L \ge 1$, there exist infinitely many $n \ge 0$ with $\omega(z)[n..n+L-1] = \omega(z')[n..n+L-1]$ (so $(\omega(z) \otimes \omega(z'))[n..n+L-1]$ contains no off-diagonal symbol $\langle a, b \rangle$ with $a \neq b$).
3. Consequently, for **Lebesgue-almost every** $z \in [0, 1) \setminus S_{\mathrm{orb}}$ and **every** non-constant projection $\phi : \{1, \dots, d\} \to \Sigma$ (including $\phi = \mathrm{id}$ and every binary coding $\Sigma = \{0, 1\}$), $\phi(\omega(z))$ is **not** strongly recurrent — neither under Salimov's literal definition (p. 1) nor under the weakened tail / "infinitely-often" definition.

### Proof

**Step 1 (Full-measure minimal, IDOC, and weakly mixing $T$).**
- The set of $\mathbb{Q}$-linearly independent vectors $\lambda \in \Delta_{d-1}$ has full Lebesgue measure $1$. For any such $\lambda$ and irreducible $\pi$, Keane (1975, *Math. Z.* **141**:25–31, §3) proves that $T$ satisfies the infinite distinct orbit condition (IDOC: $T^n(\beta_i) \neq \beta_j$ for all $n \ge 1$ and $1 \le i, j \le d-1$) and that both $T$ and the left-limit map $T_-$ on $(0, 1]$ are minimal.
  - *Self-contained verification for $d = 3, \pi = (3, 2, 1)$:* The translations on $I_1, I_2, I_3$ are $\tau_1 = \lambda_2 + \lambda_3$, $\tau_2 = \lambda_3 - \lambda_1$, $\tau_3 = -\lambda_1 - \lambda_2$. If $T^n(\beta_i) = \beta_j$ ($n \ge 1$) with visit counts $k_1, k_2, k_3 \ge 0$ ($k_1 + k_2 + k_3 = n$), then $\beta_j - \beta_i = -(k_2+k_3)\lambda_1 + (k_1-k_3)\lambda_2 + (k_1+k_2)\lambda_3 \in \{0, \pm \lambda_2\}$; $\mathbb{Q}$-independence forces $k_2 + k_3 = 0$ and $k_1 + k_2 = 0$, contradicting $n \ge 1$. Moreover, $T$ is the exact first-return map of the rotation $R_\alpha(t) = t + \alpha \bmod L$ on $\mathbb{R}/L\mathbb{Z}$, where $L = 1 + \lambda_2$ and $\alpha = \lambda_2 + \lambda_3$ (return time $1$ on $I_1 \cup I_3$ and $2$ on $I_2$, since for $t \in I_2$, $t + \alpha \in [1, 1+\lambda_2)$ and $t + 2\alpha - L = t + \lambda_3 - \lambda_1 \in [\lambda_3, \lambda_2+\lambda_3)$). By $\mathbb{Q}$-independence, $\alpha/L = (\lambda_2+\lambda_3)/(\lambda_1+2\lambda_2+\lambda_3) \notin \mathbb{Q}$, so $R_\alpha$ is minimal, hence every $T$-orbit is dense in $[0, 1)$. For $T_-$ on $(0, 1]$, we have $T_-(\beta_1) = 1$, $T_-(1) = \lambda_3 = T(\beta_1)$, $T_-(\beta_2) = \lambda_2 + \lambda_3 = T(0) = T^2(\beta_2)$, and $T_-((0, 1]) \subseteq (0, 1]$. Since $T^m(\beta_i) \notin \{\beta_1, \beta_2\}$ for all $m \ge 1$ (and $T^{m+1}(\beta_i) \neq 0$ for all $m \ge 1$, because $T(\beta_2) = 0$ and $T$ is bijective), every $T_-$-orbit either stays in $(0, 1) \setminus \{\beta_1, \beta_2\}$ (coinciding with a $T$-orbit) or hits $\{\beta_1, \beta_2, 1\}$ once and thereafter coincides with $\{T^m(\beta_1) : m \ge 1\}$ or $\{T^m(\beta_2) : m \ge 2\}$. Thus every $T_-$-orbit is also dense in $[0, 1)$.
- **Uniform recurrence of every $\omega(z)$ ($z \in [0, 1)$):** Let $u = u_0 \dots u_{\ell-1}$ be any factor occurring in some $\omega(z)$. Then $J_u = \{t \in [0, 1) : \omega(t)[0..\ell-1] = u\} = \bigcap_{j=0}^{\ell-1} T^{-j}(I_{u_j})$ is a non-empty finite union of half-open intervals $[c, d)$ (since each $I_i$ is half-open and $T$ is a right-continuous slope-$+1$ translation on each $I_i$), so $J_u$ contains a non-empty open interval $(a, b)$.
  - For each $t \in [0, 1)$, minimality of $T$ gives $n_t \ge 0$ with $T^{n_t}(t) \in (a, b)$; right-continuity with slope $+1$ gives $\varepsilon_t > 0$ with $[t, t+\varepsilon_t) \subseteq T^{-n_t}((a, b))$.
  - For each $t \in (0, 1]$, minimality of $T_-$ gives $m_t \ge 0$ with $T_-^{m_t}(t) \in (a, b)$; since $T$ has slope $+1$ on each piece, $T^m(s) \to T_-^m(t)^-$ as $s \to t^-$, giving $\delta_t > 0$ with $(t-\delta_t, t) \subseteq T^{-m_t}((a, b))$.
  - Compactness of $[0, 1]$ extracts a finite subcover from $[0, \varepsilon_0)$, $(t-\delta_t, t+\varepsilon_t)$, $(1-\delta_1, 1]$, giving $M \in \mathbb{N}_0$ with $[0, 1) \subseteq \bigcup_{n=0}^{M} T^{-n}((a, b)) \subseteq \bigcup_{n=0}^{M} T^{-n}(J_u)$. Thus for every $z \in [0, 1)$ and every $k \ge 0$, $u$ occurs in $\omega(z)$ at some position in $\{k, \dots, k+M\}$, so $\omega(z)$ is uniformly recurrent.
- **Weak mixing (cited theorem):** By **Avila and Forni** (*"Weak mixing for interval exchange transformations and translation flows"*, *Ann. of Math.* **165**(2):637–664, 2007, Theorem A — which alone suffices unconditionally for every irreducible non-rotation permutation $\pi$ and every $d \ge 3$, including $d = 3, \pi = (3, 2, 1)$; see also **Katok and Stepin**, *Uspekhi Mat. Nauk* **22**(5):81–106, 1967, transl. *Russian Math. Surveys* **22**(5):77–102, for $d = 3$), for Lebesgue-almost every $\lambda \in \mathbb{R}_+^d$ (equivalently $\lambda \in \Delta_{d-1}$ by positive rescaling conjugacy), $T$ is measure-theoretically weakly mixing with respect to Lebesgue measure $m$ on $[0, 1)$.

**Step 2 (Full-measure non-singular pairs with non-uniformly-recurrent product).**
Fix $\lambda$ in the full-measure intersection of Step 1. Since $T$ is a measure-preserving bijection, $S_{\mathrm{orb}} = \bigcup_{k \in \mathbb{Z}} T^k(\{\beta_0, \dots, \beta_{d-1}\})$ is countable, so $m(S_{\mathrm{orb}}) = 0$.
Weak mixing of $([0, 1), T, m)$ is equivalent to ergodicity of the product $([0, 1)^2, T \times T, m \times m)$.
For any measurable $A \subseteq [0, 1)^2$ with $(m \times m)(A) > 0$, set $B_A = \bigcap_{N=0}^\infty \bigcup_{n=N}^\infty (T \times T)^{-n}(A)$. Then $(T \times T)^{-1}(B_A) = B_A$, and Poincaré recurrence on the finite measure space $([0, 1)^2, m \times m)$ gives $(m \times m)(A \setminus B_A) = 0$, so $(m \times m)(B_A) \ge (m \times m)(A) > 0$; ergodicity forces $(m \times m)(B_A) = 1$.

Apply this to the countable family of positive-measure sets:
- $I_a \times I_b$ for all $a, b \in \{1, \dots, d\}$: $(m \times m)(I_a \times I_b) = \lambda_a \lambda_b > 0$;
- $U_L = \{(z, z') \in [0, 1)^2 : \omega(z)[0..L-1] = \omega(z')[0..L-1]\} = \bigsqcup_{u \in \mathcal{L}_L} (J_u \times J_u)$ for all $L \ge 1$: since $|\mathcal{L}_L| \le d^L$ and $\sum_{u \in \mathcal{L}_L} m(J_u) = 1$, Cauchy–Schwarz gives
  $$(m \times m)(U_L) = \sum_{u \in \mathcal{L}_L} m(J_u)^2 \ge \frac{1}{|\mathcal{L}_L|} \ge d^{-L} > 0.$$

Hence the countable intersection
$$\Omega = ([0, 1) \setminus S_{\mathrm{orb}})^2 \cap \bigcap_{L=1}^\infty B_{U_L} \cap \bigcap_{a,b=1}^d B_{I_a \times I_b}$$
has $(m \times m)(\Omega) = 1$.

Take any $(z, z') \in \Omega$, and set $x = \omega(z)$, $y = \omega(z')$. Both are two-sided non-singular uniformly recurrent $d$-IET words of $T$. For any non-constant map $\phi : \{1, \dots, d\} \to \Sigma$ (including $\phi = \mathrm{id}$ and every binary coding $\Sigma = \{0, 1\}$), note that any letter-to-letter projection $\phi(w)$ of a uniformly recurrent word $w$ remains uniformly recurrent (every factor of $\phi(w)$ is the $\phi$-image of some factor of $w$ and thus recurs with at most the same gap bound), so both $\phi(x)$ and $\phi(y)$ are uniformly recurrent. Choose $a, b \in \{1, \dots, d\}$ with $\phi(a) \neq \phi(b)$.
- Since $(z, z') \in B_{I_a \times I_b}$, there are infinitely many $n \ge 0$ with $(\phi(x) \otimes \phi(y))_n = \langle \phi(a), \phi(b) \rangle$.
- Since $(z, z') \in B_{U_L}$ for every $L \ge 1$, for every $L \ge 1$ there exist infinitely many $n \ge 0$ with $x[n..n+L-1] = y[n..n+L-1]$, hence $\phi(x)[n..n+L-1] = \phi(y)[n..n+L-1]$, so $(\phi(x) \otimes \phi(y))[n..n+L-1]$ contains only diagonal symbols $\langle c, c \rangle$ and **no** occurrence of $\langle \phi(a), \phi(b) \rangle$.

Therefore $\langle \phi(a), \phi(b) \rangle$ occurs infinitely often in $\phi(x) \otimes \phi(y)$ with unbounded gaps, so $\phi(x) \otimes \phi(y)$ is **not** uniformly recurrent — neither under Salimov's literal definition nor under the weakened tail / "infinitely-often" definition. By Fubini's theorem, for $m$-almost every $z \in [0, 1) \setminus S_{\mathrm{orb}}$, there is a full-measure set of $z' \in [0, 1) \setminus S_{\mathrm{orb}}$ witnessing that $\phi(\omega(z))$ is **not** strongly recurrent. $\square$

---

## 2. Background & Contrast: Rotation-Type / Sturmian Words ($d = 2$)

As noted above, the $d = 2$ unidimensional rotation case is already treated by **Charlier, Puzynina, and Vandomme** (*Discrete Math.* 2020, `arXiv:1907.00192`, Lemma 24 & Remark 26, citing **Furstenberg 1981**). For self-contained contrast with Theorem 1:

- **Literal singular failure ($d = 2$):** Let $\alpha = (\sqrt{5}-1)/2$ and let $f'$ be the flipped Fibonacci word (obtained from the fixed point of $0 \mapsto 01, 1 \mapsto 0$ by swapping $0 \leftrightarrow 1$). The lower and upper mechanical (Sturmian / $2$-IET) words starting at $z_0 = -\alpha$,
  $$x_n = \lfloor n\alpha \rfloor - \lfloor (n-1)\alpha \rfloor, \qquad y_n = \lceil n\alpha \rceil - \lceil (n-1)\alpha \rceil \qquad (n \ge 0),$$
  satisfy $(x_0, y_0) = (1, 0)$, $(x_1, y_1) = (0, 1)$, and $x_n = y_n = f'_{n-2}$ for all $n \ge 2$ (since $n\alpha \notin \mathbb{Z}$ for $n \ge 1$). Thus $x = 10f'$ and $y = 01f'$ are both uniformly recurrent Sturmian words, yet $\langle 1, 0 \rangle$ and $\langle 0, 1 \rangle$ each occur only once in $x \otimes y$ (violating Salimov's literal p. 1 definition, though the tail $[2, \infty)$ is $f' \otimes f'$).
- **Non-singular rotation codings (self-contained proof via Ellis–Numakura):** Let $\alpha \in \mathbb{R} \setminus \mathbb{Q}$, $S^1 = \mathbb{R}/\mathbb{Z}$, $R_\alpha(t) = t + \alpha \bmod 1$, let $S^1 = \bigsqcup_{j=1}^d I_j$ be a partition into half-open arcs $[c_j, c_{j+1})$ with endpoints $E = \{c_1, \dots, c_d\}$, and let $z_0 \in S^1 \setminus \bigcup_{k \in \mathbb{Z}} R_\alpha^k(E)$. Define $x_n = j \iff R_\alpha^n(z_0) \in I_j$.
  - For any uniformly recurrent $y \in \Delta^{\mathbb{N}_0}$, let $Y = \overline{\{\sigma^n y : n \ge 0\}}$ under the left shift $\sigma$. For any $w \in Y$ and any factor $v$ of $y$, if $G$ bounds distances between contiguous starting positions of $v$ in $y$, then $v$ occurs in every length-$(G + |v| - 1)$ factor of $y$ and hence in $w[0..G + |v| - 2]$; thus every orbit in $Y$ is dense and $(Y, \sigma)$ is minimal.
  - Fix any $k \ge 0$ and $L \ge 1$, put $z_k = R_\alpha^k(z_0)$, $y^{(k)} = \sigma^k y \in Y$, and $Z = \overline{\{\tau^n(z_k, y^{(k)}) : n \ge 0\}} \subseteq S^1 \times Y$ where $\tau = R_\alpha \times \sigma$. By Zorn's lemma and compactness, $Z$ contains a minimal non-empty closed $\tau$-invariant subset $M$.
  - The enveloping semigroup $E(Z, \tau) = \overline{\{\tau^n : n \ge 0\}} \subseteq Z^Z$ (pointwise convergence) is a compact Hausdorff right-topological semigroup (right-multiplication is continuous; left-multiplication by $\tau^n$ is continuous, so $\tau^n p \in E$ and thus $qp \in E$ for all $p, q \in E$).
  - Let $I = \{p \in E(Z, \tau) : p(z_k, y^{(k)}) \in M\}$ (non-empty compact left ideal) and $K = \{p \in I : \pi_Y(p(z_k, y^{(k)})) = y^{(k)}\}$. Since $\pi_Y(I(z_k, y^{(k)}))$ is non-empty, compact, and $\sigma$-invariant, minimality of $Y$ forces it to equal $Y$, so $K \neq \emptyset$. Because $\pi_Y(p(t, w))$ depends only on $w$ for every $p \in E(Z, \tau)$, $K$ is a non-empty compact subsemigroup.
  - By the Ellis–Numakura lemma (apply Zorn's lemma to obtain a minimal non-empty compact subsemigroup $H \subseteq K$ and fix $u \in H$; then $Hu = H$, so $\{p \in H : pu = u\}$ is a non-empty compact subsemigroup equal to $H$, yielding $u^2 = u$), $K$ contains an idempotent $u = u^2$. Passing to a subnet of $\tau^{n_i} \to u$ with $n_i \alpha \bmod 1 \to \beta \in S^1$ gives $\pi_X(u(t, w)) = t + \beta \bmod 1$ on $Z$. From $u^2 = u$ we get $z_k + 2\beta \equiv z_k + \beta \pmod 1$, so $\beta \equiv 0$ and $(z_k, y^{(k)}) = u(z_k, y^{(k)}) \in M$.
  - Non-singularity of $z_k$ gives $\{R_\alpha^j(z_k) : 0 \le j < L\} \cap E = \emptyset$, so an open arc $U \ni z_k$ fixes the length-$L$ coding to $x[k..k+L-1]$. Letting $V = \{w \in Y : w[0..L-1] = y[k..k+L-1]\}$, compactness and minimality of $M$ cover $M$ by finitely many $\tau^{-n}((U \times V) \cap M)$ ($0 \le n \le G$), so for every $r \ge 0$ some $n \in \{0, \dots, G\}$ satisfies $(x \otimes y)[k+r+n .. k+r+n+L-1] = (x \otimes y)[k..k+L-1]$. Hence $x \otimes y$ is uniformly recurrent. $\square$

---

## 3. Scope Limits & Non-Claims

- Exceptional non-weakly-mixing non-rotation $d$-IETs (a Lebesgue-null set of length vectors $\lambda$) fall outside Avila–Forni (2007, Theorem A) and are not claimed refuted here.
- Strong recurrence of Toeplitz words and general Sturmian generalizations (mentioned in §5 pp. 7–8 as separate claims) are outside the scope of this disproof.
- Only **non-singular** orbits are needed for Theorem 1 (it does not rely on endpoint pathologies), and it refutes both the literal definition and the weakened tail / "infinitely-often" definition.

---

## 4. Finite-Analogue Verification Script (`verify.py`)

`verify.py` is a pure-integer deterministic sanity check (zero floats, zero divisions, strict AST self-audit) checking:
1. Exact agreement of the singular Fibonacci Sturmian pair $x = 10f'$, $y = 01f'$ for $n = 0..199$ using the convergent $F_{31}/F_{32}$ (`fib_q = 2178309`, `disc = 1`, `factor_checks = 800`);
2. Irreducibility and non-rotation of $\pi = (3, 2, 1)$ plus the exact IDOC integer-coefficient check (`c1 = c3 = 0 => k1 = k2 = k3 = 0` over $0 \le k_i \le 5$);
3. Exact first-return identity $T(t) = R_\alpha^{r(t)}(t)$ for all $D = 85$ grid points of $(19, 29, 37)$ and exact left-limit boundary identities for $T_-$;
4. Exact half-open cylinder partition sums $= D$ and Cauchy–Schwarz inequality $|\mathcal{L}_L| \sum m(J_u)^2 \ge D^2$ for $L = 1..6$ on scale `(100003, 141421, 173205)` (`ul6_words = 13`, `ul6_sumsq = 20755560091`);
5. An illustrative `20000`-step integer $3$-IET orbit sanity check exhibiting both recurring $\langle 1, 2 \rangle$ (`1699` hits) and a diagonal agreement block of length `13`.

Command (exit `0`, wall time `0.02s`):

```sh
.venv/bin/python -B -W error -u targets/salimov-dmtcs522-iet-strong-recurrence/verify.py
```

Exact stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=2590
DMTCS522_PUSH_OK fib_len=610 fib_q=2178309 disc=1 diffs=[0, 1] factor_checks=800 iet3_grid_D=85 ul6_words=13 ul6_sumsq=20755560091 demo_off12=1699 demo_best_diag=13 ALL_CHECKS_PASSED
```
