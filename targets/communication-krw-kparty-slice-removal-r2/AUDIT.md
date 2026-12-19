# Blind Pro Audit Report: `communication-krw-kparty-slice-removal-r2` (`#21`)

- **Auditor:** `audit-1` (blind Pro auditor; read only `CHARTER.md`, primary `CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`)
- **Audit Date (UTC):** `2026-12-13`
- **Primary Source Checked:** `watch/snapshots/open-conjectures/conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md` (commit `be016912`, updated `2026-12-06T15:51:00Z`)
- **Candidate Artifacts Audited:**
  - `targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md`
  - `targets/communication-krw-kparty-slice-removal-r2/verify.py`
- **Classification per Charter:** Written analytic proof of explicit finite counterexample, internally audited, with exact zero-float mechanical certification of the Lucas primality proof, all integer refutation inequalities, and small-domain finite-model tests of Lemmas 1–3. (As $|\Omega| = q^{40} \approx 10^{2430}$, the counterexample is established analytically rather than by brute-force enumeration of $\Omega$; this is an internal audit, not peer review.)

---

## 1. Statement & Hypothesis Alignment (Verbatim Check)

Checked word-for-word against `CONJECTURE.md` (lines 12–53) and `TARGET.md` (lines 39–79):

1. **Exact quotation:** `TARGET.md` and `COUNTEREXAMPLE.md` Section 1 reproduce the formal setup, definitions, and conjecture of `CONJECTURE.md` without quantifier or hypothesis drift.
2. **Parameters & finite nonempty sets:** The conjecture quantifies over all integers $k \ge 3$ and finite nonempty sets $X_1, \dots, X_k$. The construction sets $k = 4 \ge 3$ ($\binom{4}{2} + 1 = 7$) and $X_1 = X_2 = X_3 = X_4 = \mathbb{F}_q^{10}$ for the 61-digit prime $q = 72 \cdot 127^{28} + 1$. Each $X_i$ is finite and nonempty ($|X_i| = q^{10}$, $|\Omega| = q^{40}$).
3. **$k$-cylinder intersection:** Each $C_i(x_{-i}) := \mathbf{1}[f_i(x_{-i}) \in I_i]$ maps $\Omega_{-i} \to \{0, 1\}$ and depends strictly on the three coordinates in $x_{-i}$. Thus $F(x) = \prod_{i=1}^4 C_i(x_{-i})$ is a genuine $4$-cylinder intersection.
4. **Positive density & threshold $\tau = \mu$:** Lemma 2 proves $\mu = \mathbb{E}_\Omega[F] = \frac{q^{10}-1}{q^{10}} \cdot \frac{|B|}{q^3} > 0$, so $\tau = \mu \in (0, \mathbb{E}_\Omega[F]]$ matches the conjecture's self-normalized threshold.
5. **Admissible $4$-slices $\mathcal{S}_4(\Omega; \mu)$:** Any $S \in \mathcal{S}_4(\Omega; \mu)$ has the form $S(x) = A(x_i) \cdot B_{\mathrm{sl}}(x_{-i})$ for some $i \in \{1, 2, 3, 4\}$ and arbitrary Boolean functions $A : X_i \to \{0, 1\}$, $B_{\mathrm{sl}} : \Omega_{-i} \to \{0, 1\}$ satisfying $\mathbb{E}_\Omega[S] = \mathbb{E}_{X_i}[A] \cdot \mathbb{E}_{\Omega_{-i}}[B_{\mathrm{sl}}] = \alpha\beta \ge \mu$. Lemma 3 holds for **every** such pair $(A, B_{\mathrm{sl}})$, including arbitrary proper subsets $B_{\mathrm{sl}} \subsetneq \Omega_{-i}$ (in particular $B_{\mathrm{sl}} \subseteq C_i$).
6. **LP duality direction & normalization:** By weak duality of the defining LP in `CONJECTURE.md` (lines 25–28), any $p : F \to \mathbb{R}_{\ge 0}$ satisfying $\sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S]$ for all $S \in \mathcal{S}_4(\Omega; \mu)$ satisfies $\sum_{x \in F} p(x) \le \mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu)$. Setting $p(x) = \frac{100 q^2}{101 |\Omega|} > 0$ on $F$ gives
   $$\sum_{x \in F} p(x) S(x) = \frac{100 q^2}{101}\,\mathbb{E}_\Omega[F \cdot S], \qquad \sum_{x \in F} p(x) = \frac{100 q^2}{101}\,\mu < 1.$$
   Normalization and inequality direction are exact (matching `CONJECTURE.md` Section "Falsifiability and Refutation Criteria", item 1).

---

## 2. Line-by-Line Mathematical Verification

### 2.1 Primality of $q$ and Behrend Sphere $B$ (Section 2.1)
- **Lucas Primality Certificate:** $L = 3 \cdot 43 - 2 = 127$ is prime; $q - 1 = 72 \cdot 127^{28} = 2^3 \cdot 3^2 \cdot 127^{28}$ has exact prime divisors $\{2, 3, 127\}$. Independently verified in Python that $7^{q-1} \equiv 1 \pmod q$ while $7^{(q-1)/p} \not\equiv 1 \pmod q$ for each $p \in \{2, 3, 127\}$. By Lucas's theorem, $\mathrm{ord}_q(7) = q - 1$, so $q$ is prime (61 decimal digits).
- **Behrend sphere & pigeonhole:** For $a \in \{0, \dots, 42\}^{28}$, $R = \sum_{j=0}^{27} a_j^2$ takes integer values in $\{0, \dots, 28 \cdot 42^2\} = \{0, \dots, 49392\}$ ($49393$ values). Since $42 < 127$, the map $a \mapsto 1 + \sum_{j=0}^{27} a_j 127^j$ is injective on $\{0, \dots, 42\}^{28}$. Pigeonhole guarantees an $R^* \in \{0, \dots, 49392\}$ with $|B_{R^*}| \ge B_{\mathrm{lb}} := \lceil 43^{28} / 49393 \rceil = 110522665759744124364654850576153615929508$.
- **Bounds & nonzero images in $\mathbb{F}_q$:** Every $x \in B$ lies in $[1, 1 + 42(127^{28}-1)/126] = [1, (127^{28}+2)/3]$. Since $3 \cdot \max B = 127^{28} + 2 < 72 \cdot 127^{28} + 1 = q$ and $q > 3$ is prime, $B$ injects into $\mathbb{F}_q \setminus \{0\}$, multiplication by $-1$ and $3$ are bijections on $\mathbb{F}_q \setminus \{0\}$, so $0 \notin I_i$ and $|I_i| = |B|$ for all $i \in \{1, 2, 3, 4\}$.

### 2.2 Symplectic $2$-Cocycle (Section 2.2)
- $\omega(x, y) = \sum_{b=1}^5 (x_{2b-1} y_{2b} - x_{2b} y_{2b-1})$ is alternating ($\omega(x, x) = 0$, $\omega(y, x) = -\omega(x, y)$) and non-degenerate ($\det J = 1 \neq 0$ in $\mathbb{F}_q$).
- Term-by-term expansion of all six pairwise terms $\omega(x_a, x_b)$ ($1 \le a < b \le 4$) confirms $f_1 - f_2 + f_3 - f_4 \equiv 0 \pmod q$ identically on $(\mathbb{F}_q^{10})^4$.

### 2.3 Lemma 1 (Behrend Uniqueness & Marginals)
- Writing $(a_1, a_2, a_3, a_4) = (x_1, -x_2, x_3, 3 x_4)$ with $x_\ell \in B$, $a_1 - a_2 + a_3 - a_4 \equiv 0 \pmod q$ becomes $x_1 + x_2 + x_3 \equiv 3 x_4 \pmod q$.
- Both sides lie in $[3, 127^{28}+2] \subset [1, q-1]$, so equality holds in $\mathbb{Z}$.
- Subtracting $3$: $(x_1 - 1) + (x_2 - 1) + (x_3 - 1) = 3(x_4 - 1)$. Each base-$127$ digit sum is at most $3 \cdot 42 = 126 < 127$, ruling out carries and forcing $a_{1,j} + a_{2,j} + a_{3,j} = 3 a_{4,j}$ for all $j \in \{0, \dots, 27\}$.
- Summing $(3 a_{4,j})^2 = (a_{1,j} + a_{2,j} + a_{3,j})^2 \le 3(a_{1,j}^2 + a_{2,j}^2 + a_{3,j}^2)$ over $j$ gives $9 R^* \le 9 R^*$, forcing $a_{1,j} = a_{2,j} = a_{3,j} = a_{4,j}$ for every $j$, hence $x_1 = x_2 = x_3 = x_4 \in B$.
- Since $b \mapsto -b$ and $b \mapsto 3b$ are injective mod $q$, each $a \in I_i$ appears in a unique solution in $\mathcal{Q}$, giving $g_i(a) = 1/q^2$. **Sound.**

### 2.4 Lemma 2 (Exact Density)
- Setting $u = x_3 - x_4$, $v = x_2 - x_4$, skew-symmetry gives $f_1(x_2, x_3, x_4) = \omega(v, u)$, $f_2 = \omega(x_1, u) + \omega(x_3, x_4)$, and $f_3 = \omega(x_1, v) + \omega(x_2, x_4)$.
- If $f_1 = a_1 \in I_1$, then $0 \notin I_1$ implies $\omega(v, u) \neq 0$, which implies $u, v$ are linearly independent (alternating form vanishes on dependent pairs). Non-degeneracy of $\omega$ makes $x_1 \mapsto (\omega(x_1, u), \omega(x_1, v))$ a surjective linear map $\mathbb{F}_q^{10} \to \mathbb{F}_q^2$, so $(f_2, f_3)$ is uniform on $\mathbb{F}_q^2$ as $x_1$ varies uniformly, while $f_4 = f_1 - f_2 + f_3$ is determined. By Lemma 1, $\mathbb{E}_{x_1}[F] = g_1(a_1) = 1/q^2$.
- Degeneracy check: $(x_2, x_3, x_4) \mapsto (v, u, x_4)$ is a bijection on $(\mathbb{F}_q^{10})^3$. When $u = 0$ (prob $q^{-10}$), $\omega(v, 0) = 0 \notin I_1$. When $u \neq 0$ (prob $1 - q^{-10}$), $v \mapsto \omega(v, u)$ is a nonzero linear functional, hence uniform on $\mathbb{F}_q$, hitting $I_1$ with probability $|B|/q$ (accounting cleanly for $v = 0$ and all $v \in u^\perp$, which map to $0 \notin I_1$).
- Therefore $\mu = \frac{q^{10}-1}{q^{10}} \cdot \frac{|B|}{q^3} > 0$. **Sound.**

### 2.5 Lemma 3 (Universal Fourier Bound for All $4$-Slices)
- **Fourier & Parseval normalizations:** Verified directly: $\mathbf{1}_I(z) = \sum_{r \in \mathbb{F}_q} \widehat{I}(r)\psi(rz)$ with $\widehat{I}(r) = \frac{1}{q}\sum_{a \in I}\psi(-ra)$ satisfies $\sum_r |\widehat{I}(r)|^2 = |I|/q$ and $\sum_r |\widehat{I}(r)| \le \sqrt{|I|}$. On $\mathbb{F}_q^{10}$, $\widehat{A}(\xi) = \mathbb{E}_x[A(x)\psi(\omega(x, \xi))]$ satisfies $\sum_{\xi} |\widehat{A}(\xi)|^2 = \alpha$ (non-degeneracy of $\omega$) and $\widehat{A}(0) = \alpha$.
- **All four coordinates ($i = 1, 2, 3, 4$):** Re-derived $\xi_i$ and the zero-frequency locus from scratch for each $i$ and cross-checked computationally at $m = 5$ ($q = 7, 13$):
  - $i = 1$: $\xi_1 = (r_1 - r_3)(x_3 - x_4) + (r_2 + r_3)(x_2 - x_4)$, zero iff $(r, -r, r)$, giving $r(f_2 - f_3 + f_4) = r f_1$.
  - $i = 2$: $\xi_2 = (r_1 + r_3)(x_3 - x_1) - (r_1 - r_2)(x_4 - x_1)$, zero iff $(r, r, -r)$, giving $r(f_1 + f_3 - f_4) = r f_2$.
  - $i = 3$: $\xi_3 = (r_1 + r_2)(x_4 - x_2) - (r_2 - r_3)(x_1 - x_2)$, zero iff $(-r, r, r)$, giving $r(-f_1 + f_2 + f_4) = r f_3$.
  - $i = 4$: $\xi_4 = (r_1 - r_3)(x_2 - x_3) + (r_2 + r_3)(x_1 - x_3)$, zero iff $(r, -r, r)$, giving $r(f_1 - f_2 + f_3) = r f_4$.
- **Zero-frequency locus:** Explicitly expanded $\sum_{r \in \mathbb{F}_q} \widehat{I_{j_1}}(\epsilon_1 r)\widehat{I_{j_2}}(\epsilon_2 r)\widehat{I_{j_3}}(\epsilon_3 r)\psi(r a)$ for each $i \in \{1, 2, 3, 4\}$: in every case, orthogonality in $r$ produces $\frac{1}{q^2}\#\{(y_1, y_2, y_3) \in I_{j_1} \times I_{j_2} \times I_{j_3} : \epsilon_1 y_1 + \epsilon_2 y_2 + \epsilon_3 y_3 \equiv a \pmod q\}$, which matches $a_1 - a_2 + a_3 - a_4 \equiv 0 \pmod q$ in all four coordinates and equals $g_i(a) = 1/q^2$ on $I_i$. Thus the zero-frequency term is $\frac{\alpha}{q^2} \mathbb{E}_{x_{-i}}[B_{\mathrm{sl}}(x_{-i}) \mathbf{1}_{I_i}(f_i)] \le \frac{\alpha\beta}{q^2}$ (tight on $B_{\mathrm{sl}} \subseteq C_i$, e.g. $S = X_1 \times C_1$, where $\mathbb{E}[F \cdot S] / \mathbb{E}[S] = 1/q^2$ exactly).
- **Non-zero-frequency locus:** For $(c_1, c_2) \in \mathbb{F}_q^2 \setminus \{(0, 0)\}$ over prime field $\mathbb{F}_q$, $(u, v)$ is uniform on $(\mathbb{F}_q^{10})^2$ as $x_{-i}$ varies uniformly over $\Omega_{-i}$, so $\xi_i = c_1 u + c_2 v$ is exactly uniform on $\mathbb{F}_q^{10}$. Since $B_{\mathrm{sl}}, \mathbf{1}_{I_i} \in \{0, 1\}$ and $|\psi(\phi_i)| = 1$, Cauchy–Schwarz and Parseval give
  $$\left|\mathbb{E}_{x_{-i}}\bigl[B_{\mathrm{sl}}(x_{-i})\mathbf{1}_{I_i}(f_i)\widehat{A}(\xi_i)\psi(\phi_i)\bigr]\right| \le \sqrt{\mathbb{E}[B_{\mathrm{sl}}^2]} \cdot \sqrt{\mathbb{E}[|\widehat{A}(\xi_i)|^2]} = \sqrt{\beta} \cdot \sqrt{\frac{\alpha}{q^{10}}} = \frac{\sqrt{\alpha\beta}}{q^5}.$$
  Summing coefficient moduli over all non-zero triples adds at most $\prod_{\ell=1}^3 \sum_{r_\ell} |\widehat{I_{j_\ell}}(r_\ell)| \le |B|^{3/2}$, proving $\mathbb{E}_\Omega[F \cdot S] \le \frac{\alpha\beta}{q^2} + \frac{|B|^{3/2}\sqrt{\alpha\beta}}{q^5}$.
- **Independent geometric cross-check:** By Lemma 1, for every $i \in [4]$ and every $x_{-i} \in C_i$, the fiber $\{x_i : (x_i, x_{-i}) \in F\}$ is a single codimension-$2$ affine subspace of $\mathbb{F}_q^{10}$; expanding the subspace indicator directly in the $\mathbb{F}_q^{10}$ Fourier basis even yields the sharper error bound $\frac{\sqrt{\alpha\beta}}{q^5}$ without $|B|^{3/2}$, independently corroborating Lemma 3. Adversarial symplectic subspace slices $W \times B_{\mathrm{sl}}$ ($u, v \in W^\perp$) were also tested and found to have density $\alpha\beta \le q^{-8}\mu \ll \mu$, well outside $\mathcal{S}_4(\Omega; \mu)$.
- **Admissible regime ($\alpha\beta \ge \mu$):** Substituting $\mu = \frac{(q^{10}-1)|B|}{q^{13}}$ and $|B| < q$ yields
  $$\frac{|B|^{3/2}}{\sqrt{\alpha\beta}\,q^5} \le \frac{|B|\,q^{3/2}}{\sqrt{q^{10}-1}} < \frac{q^{5/2}}{\sqrt{q^{10}-1}} \le \frac{1}{100 q^2} \iff 10000 q^9 \le q^{10} - 1,$$
  which holds strictly since $q > 10^{60} > 10001$. Hence $\mathbb{E}_\Omega[F \cdot S] \le \frac{101}{100 q^2}\mathbb{E}_\Omega[S]$ for every $S \in \mathcal{S}_4(\Omega; \mu)$. **Sound.**

### 2.6 Main Theorem (Refutation Inequality)
- Dual feasibility of $p(x) = \frac{100 q^2}{101 |\Omega|}$ on $F$ follows immediately from Lemma 3, yielding $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \ge \frac{100 q^2}{101}\mu$.
- Thus $(\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu))^7 > 1496 \cdot \mu$ holds if $\left(\frac{100 q^2}{101}\right)^7 \mu^6 > 1496$.
- Substituting $\mu = \frac{(q^{10}-1)|B|}{q^{13}}$ gives $q^{14 - 78} = q^{-64}$, reducing (with $|B| \ge B_{\mathrm{lb}}$) to the exact integer inequality
  $$100^7 \cdot (q^{10} - 1)^6 \cdot B_{\mathrm{lb}}^6 > 1496 \cdot 101^7 \cdot q^{64}.$$
- Note: Simultaneously using $|B| < q$ in Lemma 3 and $|B| \ge B_{\mathrm{lb}}$ in the Theorem is valid because $B_{\mathrm{lb}} \le |B| \le (127^{28}+2)/3 < q$ holds for the same sphere $B = B_{R^*}$. **Sound.**

---

## 3. Verifier Inspection & Independent Execution

- **Command run:** `.venv/bin/python -W error targets/communication-krw-kparty-slice-removal-r2/verify.py`
- **Result:** Exit code `0`, zero warnings, `ALL 5/5 CONJECTURE #21 COUNTEREXAMPLE ZERO-FLOAT SUITES: PASS (5670 ms)!`
- **Code audit of `verify.py`:**
  - Confirmed zero float literals, zero `float` references, zero true-division `/` operators in executable code, and zero banned imports (`int`, `fractions.Fraction`, `ast`, `os`, `random`, `time` only).
  - Suite 1 accurately verifies the complete Lucas primality proof of $q$ and the base-$127$ no-carry / mod-$q$ no-wrap-around inequalities.
  - Suite 2 accurately certifies $B_{\mathrm{lb}}$, $10000 q^9 \le q^{10} - 1$, `lhs > rhs`, and `lhs // rhs == 1496`. (Independently confirmed `lhs % rhs > 0`, i.e., strict inequality `lhs > 1496 * rhs`; analytically $q \nmid \mathrm{lhs}$ since $q$ is prime and $q > \max(100, B_{\mathrm{lb}})$.)
  - Suite 3 accurately verifies Behrend diagonal uniqueness on $(d=4, r=3, L=10, q=3001)$ and checks Lemmas 1–3 via exact squared-integer bounds on $(q=3, m=1)$ (exhaustive over all $6561$ points, all $4$ coordinates, all $511$ nonempty $A$, and all worst-case prefix sets $B^*$) and $(q=5, m=1)$ (all $4$ coordinates, $5$ adversarial $A$, all worst-case $B^*$). Verified all coordinate-indexing branches in lines 234–242.
  - Suite 4 accurately certifies the all-constant-$C$ corollary in pure integers for $C \in \{7, 10, 20, 50\}$ using $d_c = 3^C, r_c = 3C$, Bertrand bound $q \in (3 L_c^{r_c}, 6 L_c^{r_c})$, and $\frac{100}{101}\frac{q^{10}-1}{q^{10}} > \frac{1}{2}$.
- **Additional independent checks run by auditor:**
  - Independently re-verified all arithmetic in Section 2.1, Lemma 3, Theorem (including strict `1496 * rhs < lhs < 1497 * rhs`), and Suite 4.
  - Verified the exact $\xi_i$ formulas across all 4 coordinates on $(\mathbb{F}_q^{10})^4$ ($m = 5$, $q \in \{7, 13\}$).
  - Verified exact Lemma 1 diagonal uniqueness and exact Lemma 2 density $\mu = 96/16807$ on $(q=7, m=1, B=\{1, 2\})$, exact complex Fourier inversion of the zero-frequency locus to $1/q^2$ on all $4$ coordinates, and exact fiber uniformity ($81/9 = 9$ per $(f_2, f_3)$) at higher dimension $m = 2$ on $(\mathbb{F}_3^4)^4$.

---

## 4. Non-Blocking Cosmetic Observations

Neither observation below affects the soundness of the disproof of `communication-krw-kparty-slice-removal-r2`:

1. **Notation overload in Lemma 3 (`COUNTEREXAMPLE.md`, lines 83–108):** The symbol $B$ denotes both the Behrend sphere $B = B_{R^*} \subset \mathbb{F}_q \setminus \{0\}$ (in $|B|$) and the $\Omega_{-i}$-indicator of a $4$-slice $S(x) = A(x_i) B(x_{-i})$ (in $B(x_{-i}), \mathbb{E}[B^2]$). Every occurrence is unambiguous in context, and the algebra is completely correct.
2. **Implicit $C > 1$ in the Section 4 remark (`COUNTEREXAMPLE.md`, line 131):** The intermediate algebraic step "$|B| \gg q^{(C-3)/(C-1)}$" assumes $C > 1$ (for $0 < C \le 1$, the conclusion $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) > \mu^{1/C}$ holds immediately from the $C = 7$ theorem since $0 < \mu < 1 \implies \mu^{1/C} \le \mu^{1/7} < \mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu)$, and indeed $\mathrm{cov} > \mu \ge \mu^{1/C}$). This remark is outside the proof of the target conjecture ($C = 7$).

---

## Final Determination

Every hypothesis of `communication-krw-kparty-slice-removal-r2` is satisfied verbatim, every step of the counterexample construction and analytic proof (Lemmas 1–3 and Theorem) is mathematically rigorous with no gaps, and `verify.py` passes all exact zero-float checks under `-W error`.

**VERDICT: PASS**
