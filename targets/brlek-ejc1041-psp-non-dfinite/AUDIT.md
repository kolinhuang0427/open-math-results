# Blind Adversarial Audit Report: `brlek-ejc1041-psp-non-dfinite`

- **Auditor:** `n2-audit-11` (temporary Neon blind auditor; `notes/` completely unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"` (not peer-reviewed; not Lean-formalized)

## SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/brlek-ejc1041-psp-non-dfinite/TARGET.md` | `eb6345933d962ab5cbcee0f2a788a32e003006cca03e0cef0ab7cea8cb238e06` | Audited, unmodified |
| `targets/brlek-ejc1041-psp-non-dfinite/PROOF.md` | `bf5ed63b5ff5fa05f246772848d1e9b1b177f0b74de9a2529086dc5540211bd4` | Audited, unmodified (matches `TARGET.md` L68) |
| `targets/brlek-ejc1041-psp-non-dfinite/verify.py` | `d118d7eb255ccf43570f858b97527fe5d9a254d6a60204c37f310b7eab45cd82` | Audited, executed, unmodified (matches `TARGET.md` L69) |
| `targets/brlek-ejc1041-psp-non-dfinite/notes/check-2.md` | `84e77bcbea6a54f64e00a4d9c34462a586de79fe1b3f33c9ef5b1f6505d2dde9` | **Not read** (blind audit) |
| `targets/brlek-ejc1041-psp-non-dfinite/notes/novelty-g2-watch-1.md` | `952c1fc13ec400954550fe6776c6e38a49fb173d67cc784ef3ce44d909f543c2` | **Not read** (blind audit) |
| `targets/brlek-ejc1041-psp-non-dfinite/notes/novelty-scout-4.md` | `c4070909802012766c8f8d72e7748e0e9072b75ca7f92593e919c5bbf3295575` | **Not read** (blind audit) |
| `targets/brlek-ejc1041-psp-non-dfinite/notes/screen-verify.py` | `1f7bf16748bfecc8574b18fab7e176281d5e0796d89d12095bdf0b469b3ac9b3` | **Not read** (blind audit) |
| `ejc_v13i1r15.pdf` (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r15/pdf`, 206,799 B, 24 pp.) | `31f49d1b2843051eb2bab94fa5093946b53617849ef0ec7c1c169d770d168e74` | Primary VoR PDF downloaded to auditor scratch and verified verbatim (matches `TARGET.md` L7, L17) |

---

## 1. Primary-Source Statement Fidelity

Verified directly against the published EJC Version of Record (`ejc_v13i1r15.pdf`: Srečko Brlek, Andrea Frosini, Simone Rinaldi, Laurent Vuillon, *Tilings by translation: enumeration by a rational language approach*, *Electron. J. Combin.* **13**(1) (2006), #R15; submitted Jun 6, 2005; accepted Feb 7, 2006; published Feb 15, 2006; MSC 2000: 05A15):

- **Definitions (pp. 3–6, 13–15):** Exact match. Propositions 3.1–3.3 (pp. 5–6) characterize psp-polyominoes by $U = XY$, $L = YX$ (unique decomposition) with $X$ starting and ending with `1` and $Y$ starting and ending with `0`, where `0` = east, `1` = north, and $U, L$ meet only at $(0, 0)$ and $(k, m)$. (In the VoR, $q(x, y) = \sum_{n \ge 1} (\sum_{m \ge 1} q_{m, n} x^m) y^n = \sum_{n \ge 1} H_n(x) y^n$ with $q_{m, n}$ counting $m$ rows and $n$ columns, p. 14; D-finite is defined via a nontrivial homogeneous linear ODE in $\partial/\partial y$ with coefficients in $\mathbb{C}[x, y]$, p. 14; $\Psi_k(x)$ is the $k$-th cyclotomic polynomial, p. 15 fn. 1.)
- **Conjecture 1 (p. 15, verbatim):**
  > **Conjecture 1.** *The anisotropic generating function of psp polyominoes is not D-finite.*
  Exact character-for-character match to `TARGET.md` L29 and `PROOF.md` L10.
- **Conjecture 2 (p. 15, verbatim):**
  > **Conjecture 2.** *$H_k(x)$ is a rational generating function, and its denominator contains a factor $\Psi_k(x)$ which does not cancel with the numerator.*
  Exact character-for-character match to `TARGET.md` L31 and `PROOF.md` L12.
- **Table 2 (p. 14), $q_n$ (p. 13), and $D_1(x)$–$D_6(x)$ (p. 15):** Verified exact match to all polynomials and values quoted in `TARGET.md`, `PROOF.md`, and `verify.py`. Sections 4–5 (pp. 16–24) inspected; neither Conjecture 1 nor Conjecture 2 is modified or resolved later in the paper.

---

## 2. Line-by-Line Mathematical Audit

- **Lemma 1 (Exact Bijection, L35–63):** Airtight.
  - *Uniqueness of $(X, Y)$:* For $|X| < |X'|$, writing $X' = XZ$, $Y = ZY'$ ($Z \neq \epsilon$) yields $Z(Y'X) = (Y'X)Z$ on nonempty words, hence $Z = W^a$, $Y'X = W^b$ ($a, b \ge 1$) for primitive $W$. Splitting $Y' = W^c W_1$ ($0 \le c \le b - 1$), $W = W_1 W_2$ ($W_2 \neq \epsilon$) gives $L = W^{a+b}$ and $U = (W_2 W_1)^{a+b}$, which share $(a|W|_0, a|W|_1)$ with $0 < a|W|_0 < (a+b)|W|_0 = k$ (since $Z$ starts with `0` and ends with `1`, so $|W|_0, |W|_1 \ge 1$).
  - *Encoding $(g, c)$:* For $k = 1$, $X = 1^m$ ($m \ge 1$), $Y = 0$, $H_1(x) = x/(1 - x)$. For $k \ge 2$, $r = |X|_0 \ge 0$, $s = |Y|_0 \ge 1$, $g = r + 1 \in \{1, \dots, k\}$ uniquely decomposes $X, Y$ into $c \in \mathbb{Z}_{\ge 0}^k$ with $c_0, c_r \ge 1$ and $\mathbf{1} \cdot c = m$. Non-intersection of $U$ and $L$ outside $\{(0, 0), (k, m)\}$ is rigorously equivalent to $y_U^{\mathrm{lo}}(t) > y_L^{\mathrm{hi}}(t)$ for all $1 \le t \le k - 1$, i.e., $M^{(g)} c \ge \mathbf{1}$. Both $g \neq k$ and $c_0, c_{g-1} \ge 1$ follow automatically from rows $t = 1$ and $t = k - 1$ of $M^{(g)} c \ge \mathbf{1}$.

- **Lemma 2 (Total Unimodularity & $\{0, 1\}$-Extreme Rays, L66–86):** Airtight.
  - (1) Row-differencing any $r \times r$ submatrix $B$ of $M^{(g)}$ yields $\widetilde{B}_{m, i} = \mathbf{1}[i \in J_m] - \mathbf{1}[(i - g) \bmod k \in J_m]$ on pairwise disjoint blocks $J_1, \dots, J_{r+1}$, so each column has at most one $+1$ and at most one $-1$; induction via cofactor expansion gives $\det \widetilde{B} \in \{-1, 0, +1\}$. Appending $I_k$ preserves TU by cofactor expansion along $I_k$-rows.
  - (2) For any primitive integer extreme-ray generator $w \in \mathbb{Z}_{\ge 0}^k \setminus \{0\}$ of the pointed rational cone $K_g$, a rank-$(k - 1)$ active submatrix $B$ augmented by $e_j^T$ (for any $w_j > 0$, necessarily not a row of $B$) is invertible with $\det \in \{\pm 1\}$, so $w^* = \widehat{B}^{-1} e_k = w / w_j \in \mathbb{Z}^k$, forcing $w_j = 1$ by primitivity.
  - (3)–(4) If $d = \gcd(g, k) > 1$, the $d \ge 2$ disjoint-support nonzero indicators $\mathbf{e}^{(a)}$ lie in $\ker M^{(g)} \cap \mathbb{R}_{\ge 0}^k \subseteq K_g$ and sum to $\mathbf{1}$, so $\mathbf{1}$ is not extreme and every extreme ray has $1 \le \mathbf{1} \cdot w \le k - 1$. If $\gcd(g, k) = 1$, $j \mapsto (j + g) \bmod k$ is a single $k$-cycle, so $\ker M^{(g)} = \mathbb{R}\mathbf{1}$; hence $\mathbf{1}$ is extreme (since $\mathbf{1} = u + v$ in $K_g$ forces $M^{(g)} u = M^{(g)} v = 0$), and every other primitive extreme ray $w$ has $1 \le \mathbf{1} \cdot w \le k - 1$ and $\sum_{t=1}^{k-1} (M^{(g)} w)_t \ge 1$.

- **Lemma 3 (Simplicial Cone Rationality & Boundary Series, L89–122):** Airtight.
  - (1) For nontrivial face $F \subseteq K_g$, the compact polytope $P_F = F \cap \{\mathbf{1} \cdot c = 1\}$ has vertices $w / (\mathbf{1} \cdot w)$ and admits a vertex-only pulling triangulation $\Delta_1, \dots, \Delta_L$ (a finite geometric simplicial complex). Every nonempty intersection $\Delta_T$ is a closed simplex whose rays $w^{(1)}, \dots, w^{(p)}$ are linearly independent (as affinely independent points in $\{\mathbf{1} \cdot c = 1\}$), with $\mathrm{cone}(\Delta_T) = \bigcap_{\ell \in T} \mathrm{cone}(\Delta_\ell)$. Unique fundamental-parallelepiped decomposition $c = \gamma + \sum n_a w^{(a)}$, upward-closure of $U_\gamma$ (since $u_t(w^{(a)}) \ge 0$), Dickson's Lemma, and inclusion-exclusion over $\emptyset \neq R \subseteq [s_\gamma]$ (handling $s_\gamma = 0$ cleanly as $0$, and ensuring $c_R \in K_g^\circ$ so all exponents are $\ge 0$) yield the rational representation with absolute convergence whenever $|z_w| < 1$ for all extreme rays $w$ of $F$.
  - (2) $(1 - x^k) F_g(x; y) = S_g(x; y)$ holds formally via the bijection $c \mapsto c + \mathbf{1}$ onto $\{c \in K_g^\circ : \min_i c_i \ge 1\}$. Inclusion-exclusion over proper faces $F_J = K_g \cap \{c_j = 0 \;\forall j \in J\}$ ($J \neq \emptyset$) excludes $\mathbf{1}$. Setting $y = \mathbf{1}$ gives $f_g \in \mathbb{Q}(x)$; for $\gcd(g, k) > 1$, every denominator factor at $\zeta_k$ is $1 - \zeta_k^{\mathbf{1} \cdot w} \neq 0$, so $f_g$ is holomorphic at $\zeta_k$. For $\gcd(g, k) = 1$, every denominator factor of every $\Phi_{F_J}$ is nonzero at $(\zeta_k; 1, \dots, 1)$, so $S_g(x; y)$ is holomorphic/continuous near $(\zeta_k; 1, \dots, 1)$; matching $(1 - x^k) f_g(x) = S_g(x; 1, \dots, 1)$ on $\{|x| < 1\}$ gives $\lim_{x \to \zeta_k} (1 - x^k) f_g(x) = S_g(\zeta_k; 1, \dots, 1)$ (at most a simple pole); and for every $\rho \in (0, 1)$, $|z_w| = \rho^{\sum_t u_t(w)} \le \rho < 1$, so the series for $S_g(\zeta_k; \rho, \dots, \rho)$ converges absolutely to the rational function value and approaches $S_g(\zeta_k; 1, \dots, 1)$ as $\rho \to 1^-$.

- **Lemma 4 (Exact Galois-Trace Residue, L125–156):** Airtight. Augmenting $v \in \mathbb{Z}_{\ge 0}^{k-1}$ by $v_0 = v_k = -1$ gives $c_{t-1} - c_{(t-1+g)\bmod k} = v_t - v_{t-1}$ ($1 \le t \le k$), uniquely solved along the $k$-cycle $i_j = jg \bmod k$ by $z_j = z_0 - d_j(v)$ with $z_0 = \max_j d_j(v)$ (closing cleanly because $v_k - v_0 = 0$). Exact index-counting in $D(v) = \sum_{\ell=0}^{k-1} (k - 1 - \ell)(v_{i_\ell + 1} - v_{i_\ell})$ confirms $\mathbf{1} \cdot c \equiv -D(v) \equiv g^{-1}(1 - \sum_{t=1}^{k-1} v_t) \pmod k$. Re-indexing the absolutely convergent series at $\rho \in (0, 1)$, taking $\rho \to 1^-$, applying $(1 - \zeta_k^{-a})^{k-1} = (-1)^{k-1} \zeta_k^a (1 - \zeta_k^a)^{k-1}$, and summing over $(\mathbb{Z}/k\mathbb{Z})^\times$ yields $\lim_{x \to \zeta_k} (1 - x^k) H_k(x) = (-1)^{k-1} \mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}((1 - \zeta_k)^{-(k-1)})$.

- **Lemma 5 (Nonvanishing of $T_k$, L159–191):** Airtight. Exact Newton-identity computations for $k = 2, 3, 4, 5, 6$ yield $T_k = \frac{1}{2}, \frac{1}{3}, -\frac{1}{2}, -\frac{4}{5}, 1$, so $(-1)^{k-1} T_k = -\frac{1}{2}, \frac{1}{3}, \frac{1}{2}, -\frac{4}{5}, -1$ (all verified independently). For $k \ge 7$, $\theta = \pi/k \in (0, \pi/7]$: the angle identity $(k - 1)(\frac{\pi}{2} - \theta) = \frac{k - 3}{2}\pi + \theta$, the exact parity split for $|A_k|$, the concavity bound $\sin(g\theta) \ge \sin(2\theta) = 2\sin\theta\cos\theta$ for $2 \le g \le k - 2$, $2\cos\theta > \sqrt{3}$, Jordan's inequality $\sin\theta \ge 2/k$, and both induction bounds (odd $k \ge 7$: $16 < 3^7$, $\frac{k-2}{k-3} \le \frac{5}{4} < \sqrt{3}$; even $k \ge 8$: $100 < 3^7$, $k^2 - 7k + 4 > 0$, $\frac{3}{2} < \sqrt{3}$) are all exact, giving $|B_k| < |A_k|$ and $|T_k| > 0$.

- **Theorem 1 (L194–217):** Airtight.
  - *Part (1):* For $k = 1$, trivial. For $k \ge 2$, finite nonzero $\lim_{x \to \zeta_k} (1 - x^k) H_k(x)$ implies $H_k = P_k / Q_k \in \mathbb{Q}(x)$ (lowest terms) has a simple pole at $\zeta_k$, so $Q_k(\zeta_k) = 0$ and the minimal polynomial $\Psi_k(x) \in \mathbb{Q}[x]$ divides $Q_k(x)$.
  - *Part (2):* $\mathbb{Q}$-basis projection produces a nontrivial ODE over $\mathbb{Q}[x, y]$ with $\deg_y \le M$, $\deg_x \le D$ (never assuming $p_d \neq 0$ survives; $r = \min\{i - j : p_{j, i} \neq 0\}$ and $s = \max\{j : p_{j, j+r} \neq 0\}$ are well-defined, including $d = 0$, $r < 0$, $D = 0$). Extracting $[y^{k+r}]$ for $k \ge M + d + 1$ gives $k + r \ge M + 1 \ge 1$ and $k' = k + r - (i - j) \in [1, k]$, with $A_k(x) = \sum_{\ell=0}^D a_\ell(k) x^\ell$ having $a_{\ell_0} \in \mathbb{Q}[k] \setminus \{0\}$ (degree $s$). For every prime $p > \max(M + d + 1, D + 1)$, every $H_{k'}$ ($1 \le k' < p$) has poles only at roots of unity of order $\le k' < p$, hence is holomorphic at $\zeta_p$, while $H_p$ has a simple pole; thus $A_p(\zeta_p) = 0$, $\Psi_p \mid A_p$, and $\deg \Psi_p = p - 1 > D$ forces $A_p \equiv 0$, giving $a_{\ell_0}(p) = 0$ for infinitely many primes, contradiction. Bivariate Lipshitz D-finiteness implies a $\partial_y$-ODE, and the involution $(u, v) \mapsto (m - v, k - u)$ with path reversal maps $(U, L) = (XY, YX)$ to $(\overline{Y}\overline{X}, \overline{X}\overline{Y})$ (where $\overline{w}$ reverses $w$ and swaps $0 \leftrightarrow 1$), giving $q_{m, k} = q_{k, m}$, so $q$ is not D-finite in $x$ either.

---

## 3. Computational Verification

### 3.1 Repository Verifier (`verify.py`)

- **Command executed:**
  ```
  .venv/bin/python -B -W error -u targets/brlek-ejc1041-psp-non-dfinite/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3972
  LEMMA1_BIJECTION_OK sp=2..11 q11=370 dups=0
  LEMMA2_TU_AND_GCD_OK det_checks=622 k6_diff_ok=True
  LEMMA4_MODK_OK k=2..8 samples=126
  LEMMA5_NEWTON_DOM_OK alt_kTk=-1,1,1,-4,-1 k7_25_exact=True
  EXACT_H1_H5_OK psi_uncancelled=1,2,3,4,5
  ALL_CHECKS_PASSED
  ```

### 3.2 Independent Clean-Room Sanity Checks

Wrote and ran an independent verifier (`clean_audit_brlek.py` in the auditor's isolated scratch directory, no code reused from `verify.py`, no files added to `targets/`):

1. **Direct brute-force parallelogram-polyomino enumeration ($n = 2..10$):** Generated all `6,917` parallelogram polyominoes from raw N/E lattice paths, tested every split $U = XY, L = YX$ for uniqueness (finding `364` psp-polyominoes, 0 non-unique), verified exact equality of the resulting sets with $\bigsqcup_{g=1}^{k-1} K_g^\circ$, matched every cell of EJC Table 2 ($n = 2..10$) and $q_{11} = 370, q_{12} = 751$ (EJC p. 13), verified the reflection involution on all `364` objects, and confirmed $H_5$ through $m = 16$ matches `TARGET.md` L66 and clears against $d_5$ to `[0, 1, 4, 13, 30, 54, 77, 94, 99, 90, 62, 34, 14, 4, 0, 0, 0]`.
2. **Extended Lemma 2 checks (exact `Fraction` linear algebra):** Verified all `2,305` square submatrices of $M^{(g)}$ on $k = 6$ (sizes $1..5$) and all `1,106` square submatrices of $A^{(g)} = \binom{M^{(g)}}{I_k}$ on $k = 2..4$ have $\det \in \{-1, 0, 1\}$. Directly computed all actual extreme rays of $K_g$ for $k = 2..5$ (ray counts `(2,1):2, (3,1):4, (3,2):3, (4,1):8, (4,2):4, (4,3):4, (5,1):16, (5,2):7, (5,3):8, (5,4):5`), confirming every ray lies in $\{0, 1\}^k \setminus \{0\}$, $\mathbf{1}$ is extreme iff $\gcd(g, k) = 1$, and all other rays satisfy $1 \le \mathbf{1} \cdot w \le k - 1$ (and $\sum u_t(w) \ge 1$ when $\gcd = 1$).
3. **Exhaustive Lemma 3–4 checks:** Verified injectivity, exact inverse, and $\mathbf{1} \cdot c \equiv g^{-1}(1 - \sum v_t) \pmod k$ for $\Theta$ over all $v \in \{0, 1, 2\}^{k-1}$ for $k = 2..6$, $\gcd(g, k) = 1$ (`885` vectors). For $k = 4$, verified exact $f_2(x) = x^2 / ((1-x)^2 (1-x^2)^2)$ (holomorphic at $i$), exact $f_3(x) = x^3 / ((1-x)^3 (1-x^4))$ (residue $(1+i)/4$ at $i$), $f_1 + f_2 + f_3 = H_4$ through $m = 14$, and Lemma 4's individual residues $(1-i)/4$ and $(1+i)/4$ (sum $1/2$). Also verified direct unbijected series summation of $S_g(\zeta_k; \rho, \dots, \rho)$ over $K_{g, 0}^\circ$ against $\zeta_k^{g^{-1}} / (1 - \rho \zeta_k^{-g^{-1}})^{k-1}$ for $(k, g) = (4, 1), (4, 3)$ at $\rho = 0.25$ (error `2.612e-06`) and non-trivial $(5, 2), (5, 3)$ at $\rho = 0.1$ (error `1.834e-06`).
4. **Independent Lemma 5 Galois-trace & dominance checks:** Computed $\mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}((1 - \zeta_k)^{-(k-1)})$ directly by polynomial inversion and multiplication-matrix trace in $\mathbb{Q}[x]/(\Psi_k(x))$ (independent of Newton's identities) for $k \in \{2, 3, 4, 5, 6, 7, 8, 9, 10, 12\}$, obtaining `1/2, 1/3, -1/2, -4/5, 1, 29/7, -5, -39, 47, -724`. Verified exact residue of $H_5$ at $\zeta_5$ in $\mathbb{Q}[x]/(\Psi_5)$ is `-4/5`. Verified $|B_k| < |A_k|$ and $T_k \neq 0$ numerically for all $k = 7..200$. All passed (`CLEAN_AUDIT_BRLEK_ALL_PASSED`, exit code `0`).

---

## 4. Blocking Defects

None.

---

## 5. Minor Non-Blocking Nits

1. **`TARGET.md` L19 (page range):** Cites `Section 3, pp. 7–15`; Section 3 starts on p. 5, with Propositions 3.1–3.3 on pp. 5–6.
2. **`TARGET.md` L17 (age rounding):** `2006-02-15` to `2026-12-28` is `20.86` years (truncated to `20.8`; `20.9` if rounded).
3. **`PROOF.md` L165 (Newton's identity phrasing):** The first formula $p_r = \sum_{j=1}^{\min(r, \varphi(k))} (-1)^{j-1} e_j p_{r-j}$ holds strictly for $r > \varphi(k)$; the immediately following parenthetical states the correct $r \le \varphi(k)$ formula, and all five explicit calculations on L166–170 are exact.
4. **`PROOF.md` (minor symbol reuse):** $\mathbf{1}$ defined as $\in \mathbb{Z}^k$ (L33) and also used in $\mathbb{Z}^{k-1}$ for $M^{(g)} c \ge \mathbf{1}$ (L40); $c$ used as an exponent (L48) and vector; $e_j^T$ is $0$-indexed while $e_k$ in $\widehat{B}^{-1} e_k$ (L81) is the $1$-indexed last basis vector; `(x, y) \mapsto (m - y, k - x)` (L216) reuses the series variables $x, y$, and $\overline{w}$ (explicitly defined on L216 as reverse-and-flip) differs from EJC p. 4's mirror-only notation. All unambiguous in context.
5. **`verify.py` (docstring/comment/hygiene nits):**
   - Unused `import sys` (L24).
   - Docstring L12–13 says `exact Bareiss/cofactor det in {-1, 0, 1} for all square submatrices up to size 4 on k = 2..6`; `det_int` uses cofactor expansion (not Bareiss) and runs on `k = 2..5` only (`k = 6` checks size-3 row-difference columns; `PROOF.md` L224 states this accurately). Also L13–14 mentions the `{0, 1}-extreme-ray` dichotomy without directly enumerating extreme rays (verified in clean-room check above for `k = 2..5`).
   - Comments L336 and L338 omit `* den_e^{j-1}` (the actual code on L350 includes it).
   - Comment L388 says `even k = 8..26`, while the loop `range(7, 26)` stops at even `k = 24` (matching printout `k7_25_exact=True`).
   - Printout key `alt_kTk=-1,1,1,-4,-1` (L399) reports the numerators of $(-1)^{k-1} T_k$, not $(-1)^{k-1} k T_k$ (e.g., at $k = 4$, $(-1)^3 \cdot 4 T_4 = 2$ while the numerator of $1/2$ is `1`); the exact rational equality check on L357 is correct.
   - `check_lemma1_bijection` (L191) only checks `(U, L)` uniqueness for `k <= 6` without enumerating raw parallelogram polyominoes directly (verified in clean-room check above for `n = 2..10`).
6. **`TARGET.md` L49 (minor historical note):** Attributes the non-D-finiteness of `A079500` to Frosini–Rinaldi (2006); EJC 2006 p. 9 already proves it for `PSP^-` via Flajolet's argument.

---

## 6. Non-Claims & Scope Boundaries

- **Univariate semi-perimeter GF $q(x) = q(x, x)$:** Conjecture 1 concerns the *anisotropic* generating function $q(x, y)$. Non-D-finiteness of the specialization $q(x) = \sum_{n \ge 2} q_n x^n$ does not follow from non-D-finiteness of $q(x, y)$ and is **not** claimed.
- **Exact reduced denominators $D_k(x)$ & numerator degrees:** Only Conjecture 2 is claimed (rationality, $\Psi_k \mid Q_k$ in lowest terms, simple pole at $\zeta_k$, and all poles of $H_k$ at roots of unity of order $\le k$). Exact multiplicities of lower-order $\Psi_d$ ($d < k$) and $\deg P_k < \deg Q_k$ are **not** claimed.
- **Bounded novelty spot-check:** This is a blind mathematical and source-fidelity audit (`notes/` unread), not a Gate 3 novelty audit. A quick check of OEIS `A244521` and Semantic Scholar (`13` citers of `doi:10.37236/1041`, including Ascolese–Frosini–Rinaldi 2026 on prime double square polyominoes and a 2024 paper on isohedral polyominoes) surfaced no prior proof of Conjectures 1 or 2; OpenAlex `filter=cites:` was not queried due to rate limiting. Gate 3 novelty clearance remains with a disjoint watcher.
- **No formalization or peer review:** `verify.py` verifies finite algebraic/combinatorial identities only (not Dickson's Lemma, pulling triangulation, or complex analysis). Nothing here is formalized in Lean 4 or externally peer-reviewed.
